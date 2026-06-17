"""
utils/message_cleaner.py — Automatic cleanup of old bot messages.

Uses global in-memory tracking + monkey-patching to automatically delete
all previous bot messages on every new user message.

Excel file messages are NEVER deleted.
"""
from collections import defaultdict

from aiogram import Bot, BaseMiddleware
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from utils.logger import logger

# ── Global tracking ─────────────────────────────────────────────
# chat_id -> list of message_ids to delete on next user input
_bot_messages: dict[int, list[int]] = defaultdict(list)
_MAX_TRACKED_PER_CHAT = 30


def _track_message(chat_id: int, message_id: int) -> None:
    ids = _bot_messages[chat_id]
    ids.append(message_id)
    # Keep only the most recent N to limit memory
    if len(ids) > _MAX_TRACKED_PER_CHAT:
        ids[:] = ids[-_MAX_TRACKED_PER_CHAT:]


def _forget_message(chat_id: int, message_id: int) -> None:
    """Remove a specific message from tracking (e.g. if already deleted)."""
    try:
        _bot_messages[chat_id].remove(message_id)
    except ValueError:
        pass


async def delete_tracked_messages(bot: Bot, chat_id: int) -> None:
    """Delete all tracked bot messages for a chat."""
    for mid in _bot_messages.get(chat_id, []):
        try:
            await bot.delete_message(chat_id, mid)
        except Exception:
            pass
    _bot_messages[chat_id] = []


# ── Monkey-patches ─────────────────────────────────────────────
_original_send_message = Bot.send_message
_original_send_document = Bot.send_document
_patches_applied = False


async def _patched_send_message(self, chat_id, text, **kwargs):
    msg = await _original_send_message(self, chat_id, text, **kwargs)
    _track_message(chat_id, msg.message_id)
    return msg


async def _patched_send_document(self, chat_id, document, **kwargs):
    msg = await _original_send_document(self, chat_id, document, **kwargs)
    # Never delete Excel / spreadsheet file messages
    caption = kwargs.get("caption", "") or ""
    doc_filename = getattr(document, "filename", "") or getattr(document, "file_name", "") or ""
    is_excel = ".xlsx" in doc_filename or ".xls" in doc_filename or "excel" in caption.lower()
    if not is_excel:
        _track_message(chat_id, msg.message_id)
    return msg


def apply_monkey_patches():
    """Apply monkey-patches to Bot.send_message and Bot.send_document."""
    global _patches_applied
    if _patches_applied:
        return
    Bot.send_message = _patched_send_message
    Bot.send_document = _patched_send_document
    _patches_applied = True
    logger.info("Applied message tracking patches to Bot")


def remove_monkey_patches():
    """Restore original Bot methods."""
    global _patches_applied
    if not _patches_applied:
        return
    Bot.send_message = _original_send_message
    Bot.send_document = _original_send_document
    _patches_applied = False


# ── Middleware ─────────────────────────────────────────────────
class MessageCleanupMiddleware(BaseMiddleware):
    """Deletes all tracked bot messages before every user message handler."""

    async def __call__(self, handler, event: Message, data: dict):
        if hasattr(event, "chat") and hasattr(event, "from_user"):
            bot: Bot = data.get("bot")
            if bot:
                await delete_tracked_messages(bot, event.chat.id)
        return await handler(event, data)


# ── Convenience helpers (optional, for handlers that want explicit control) ──

async def try_delete_message(bot: Bot, chat_id: int, message_id: int | None) -> bool:
    """Try to delete a message, return True if successful"""
    if not message_id:
        return False
    try:
        await bot.delete_message(chat_id=chat_id, message_id=message_id)
        _forget_message(chat_id, message_id)
        return True
    except Exception as e:
        logger.debug(f"Could not delete message {message_id}: {e}")
        return False


async def store_message_id(state: FSMContext, message: Message) -> None:
    """Store message ID in FSM state for later deletion (legacy)."""
    if message and message.message_id:
        data = await state.get_data()
        msg_ids = data.get("msg_ids", [])
        msg_ids.append(message.message_id)
        await state.update_data(msg_ids=msg_ids)


async def clean_old_messages(bot: Bot, chat_id: int, state: FSMContext) -> None:
    """Delete all stored message IDs from state (legacy)."""
    data = await state.get_data()
    msg_ids = data.get("msg_ids", [])
    for msg_id in msg_ids:
        await try_delete_message(bot, chat_id, msg_id)
    await state.update_data(msg_ids=[])


async def send_and_store(bot: Bot, state: FSMContext, chat_id: int, text: str,
                         reply_markup=None, parse_mode=None) -> Message:
    """Send message, store its ID, and return the message."""
    msg = await bot.send_message(
        chat_id=chat_id,
        text=text,
        reply_markup=reply_markup,
        parse_mode=parse_mode,
    )
    await store_message_id(state, msg)
    return msg


async def delete_user_message(message: Message) -> None:
    """Try to delete user's message."""
    try:
        await message.delete()
    except Exception:
        pass


async def clean_chat_on_start(bot: Bot, chat_id: int, state: FSMContext) -> None:
    """Clean chat when starting fresh (like /start)."""
    await clean_old_messages(bot, chat_id, state)
    await state.clear()


async def answer_and_delete_prev(bot: Bot, state: FSMContext, message: Message, text: str,
                                 reply_markup=None, parse_mode=None):
    """(Legacy) delete previous bot messages, answer, and store new message ID.

    With the global middleware this is redundant for cleanup,
    but still useful for deleting the user's own message.
    """
    await clean_old_messages(bot, message.chat.id, state)
    await delete_user_message(message)
    msg = await bot.send_message(
        chat_id=message.chat.id,
        text=text,
        reply_markup=reply_markup,
        parse_mode=parse_mode,
    )
    await store_message_id(state, msg)
    return msg