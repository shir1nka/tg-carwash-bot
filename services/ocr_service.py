import io
import glob
import base64
import os
import re
import shutil
import subprocess
import aiohttp
import pytesseract
from PIL import Image
from aiogram import Bot
from aiogram.types import PhotoSize
from utils.logger import logger

# Whitelist: only characters that appear on license plates (Cyrillic lookalikes + Latin)
PLATE_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ABEKMHOPCTYX"
OCR_SPACE_API_URL = os.getenv("OCR_SPACE_API_URL", "https://api.ocr.space/parse/image")
OCR_SPACE_API_KEY = os.getenv("OCR_SPACE_API_KEY")

# ── Auto-detect tesseract binary ─────────────────────────────────────────

_TESSERACT_PATHS = [
    "/usr/bin/tesseract",
    "/usr/local/bin/tesseract",
    "/app/.apt/usr/bin/tesseract",
    "/app/.apt/usr/local/bin/tesseract",
    "/app/tesseract",
    "/opt/tesseract/bin/tesseract",
    "/home/tesseract/bin/tesseract",
    "/var/lib/tesseract/tesseract",
    "/usr/share/tesseract-ocr/tesseract",
    "/snap/bin/tesseract",
    "/usr/local/tesseract/bin/tesseract",
    "/opt/homebrew/bin/tesseract",
    "/root/.local/bin/tesseract",
    "/app/vendor/bin/tesseract",
    "/app/node_modules/.bin/tesseract",
    "/app/.nix-profile/bin/tesseract",
    "/nix/var/nix/profiles/default/bin/tesseract",
    "/layers/heroku_apt/apt/usr/bin/tesseract",
    "/layers/paketo-buildpacks_apt/apt/usr/bin/tesseract",
    "/workspace/.apt/usr/bin/tesseract",
    r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
]

_TESSERACT_GLOBS = [
    "/nix/store/*/bin/tesseract",
    "/nix/store/*-tesseract-*/bin/tesseract",
    "/layers/*/apt/usr/bin/tesseract",
    "/opt/*/bin/tesseract",
]


def _is_tesseract_binary(path: str) -> bool:
    try:
        result = subprocess.run(
            [path, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False

    output = f"{result.stdout}\n{result.stderr}".lower()
    return result.returncode == 0 and "tesseract" in output


def _find_tesseract() -> str | None:
    # Check environment variable first (fastest)
    env = os.getenv("TESSERACT_CMD")
    if env:
        env_path = shutil.which(env) if os.path.basename(env) == env else env
        if env_path and os.path.isfile(env_path) and os.access(env_path, os.X_OK) and _is_tesseract_binary(env_path):
            logger.info(f"Tesseract found via TESSERACT_CMD: {env_path}")
            return env_path
        logger.warning(f"TESSERACT_CMD is set but is not a valid Tesseract binary: {env}")

    # Check system PATH (fast)
    found = shutil.which("tesseract")
    if found and _is_tesseract_binary(found):
        logger.info(f"Tesseract found in system PATH: {found}")
        return found

    # Check predefined paths (slower, only if needed)
    for path in _TESSERACT_PATHS:
        if os.path.isfile(path) and os.access(path, os.X_OK) and _is_tesseract_binary(path):
            logger.info(f"Tesseract found at: {path}")
            return path

    for pattern in _TESSERACT_GLOBS:
        for path in glob.glob(pattern):
            if os.path.isfile(path) and os.access(path, os.X_OK) and _is_tesseract_binary(path):
                logger.info(f"Tesseract found by pattern {pattern}: {path}")
                return path

    logger.warning(
        "Tesseract diagnostics: TESSERACT_CMD=%r, PATH=%r, TESSDATA_PREFIX=%r",
        os.getenv("TESSERACT_CMD"),
        os.getenv("PATH"),
        os.getenv("TESSDATA_PREFIX"),
    )
    return None


def get_ocr_diagnostics() -> str:
    path = _find_tesseract()
    path_entries = [p for p in os.getenv("PATH", "").split(os.pathsep) if p]
    existing_candidates = [
        p for p in _TESSERACT_PATHS
        if os.path.exists(p)
    ]

    lines = [
        "OCR diagnostics",
        f"active_path: {_tesseract_path or 'not set'}",
        f"fresh_check: {path or 'not found'}",
        f"TESSERACT_CMD: {os.getenv('TESSERACT_CMD') or 'not set'}",
        f"TESSDATA_PREFIX: {os.getenv('TESSDATA_PREFIX') or 'not set'}",
        f"OCR_SPACE_API_KEY: {'set' if OCR_SPACE_API_KEY else 'not set'}",
        f"PATH entries: {len(path_entries)}",
    ]

    if path_entries:
        lines.append("PATH:")
        lines.extend(f"- {entry}" for entry in path_entries[:25])
        if len(path_entries) > 25:
            lines.append(f"- ... and {len(path_entries) - 25} more")

    if existing_candidates:
        lines.append("Existing candidates:")
        lines.extend(f"- {candidate}" for candidate in existing_candidates[:20])

    return "\n".join(lines)


_tesseract_path = _find_tesseract()
if _tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = _tesseract_path
    logger.info(f"Tesseract found: {_tesseract_path}")
elif OCR_SPACE_API_KEY:
    logger.info("Tesseract not found; OCR.space fallback is enabled")
else:
    logger.warning("Tesseract not found — OCR feature will be unavailable")


async def _extract_text_with_ocr_space(image_bytes: bytes, photo_id: str) -> str | None:
    if not OCR_SPACE_API_KEY:
        return None

    encoded = base64.b64encode(image_bytes).decode("ascii")
    data = {
        "base64Image": f"data:image/jpeg;base64,{encoded}",
        "language": "eng",
        "isOverlayRequired": "false",
        "scale": "true",
        "OCREngine": "2",
    }

    try:
        timeout = aiohttp.ClientTimeout(total=30)
        headers = {"apikey": OCR_SPACE_API_KEY}
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(OCR_SPACE_API_URL, data=data, headers=headers) as response:
                payload = await response.json(content_type=None)

        if payload.get("IsErroredOnProcessing"):
            logger.warning(f"OCR.space error for photo {photo_id}: {payload.get('ErrorMessage')}")
            return None

        parsed_results = payload.get("ParsedResults") or []
        text = "\n".join((item.get("ParsedText") or "") for item in parsed_results)
        cleaned = re.sub(r'[^A-Za-z0-9]', '', text).strip().upper()
        if len(cleaned) >= 3:
            logger.info(f"OCR.space extracted: '{cleaned}' from photo {photo_id}")
            return cleaned

        return None
    except Exception as e:
        logger.error(f"OCR.space request error: {e}")
        return None


async def extract_text_from_photo(bot: Bot, photo: PhotoSize) -> str | None:
    try:
        file_info = await bot.get_file(photo.file_id)
        file_bytes = await bot.download_file(file_info.file_path)
        image_bytes = file_bytes.read()

        if not _tesseract_path:
            return await _extract_text_with_ocr_space(image_bytes, photo.file_id)

        image = Image.open(io.BytesIO(image_bytes))

        config = r'--psm 7 -c tessedit_char_whitelist=' + PLATE_CHARS
        text = pytesseract.image_to_string(image, lang='eng', config=config)

        cleaned = re.sub(r'[^A-Za-z0-9]', '', text).strip().upper()
        if len(cleaned) >= 3:
            logger.info(f"OCR extracted: '{cleaned}' from photo {photo.file_id}")
            return cleaned

        return None
    except Exception as e:
        logger.error(f"OCR error: {e}")
        return None
