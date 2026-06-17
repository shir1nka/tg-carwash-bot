# Pella App Deployment Guide

## Tesseract OCR Setup

### Step 1: Enable Tesseract Addon
1. Go to your Pella App dashboard
2. Navigate to the "Addons" section
3. Find and enable the "Tesseract OCR" addon
4. Wait for the addon to be fully installed

### Step 2: Verify Tesseract Installation
After enabling the addon, the bot will automatically search for Tesseract in these locations:
- `/usr/bin/tesseract`
- `/usr/local/bin/tesseract`
- `/app/.apt/usr/bin/tesseract`
- `/app/.apt/usr/local/bin/tesseract`
- `/app/tesseract`
- `/opt/tesseract/bin/tesseract`
- `/home/tesseract/bin/tesseract`
- `/var/lib/tesseract/tesseract`
- `/usr/share/tesseract-ocr/tesseract`
- `/snap/bin/tesseract`

### Step 3: Check Logs
Deploy your bot and check the logs for Tesseract detection messages:
- `Searching for Tesseract OCR...`
- `Tesseract found at: [path]` (if successful)
- `Tesseract not found in any location` (if failed)

### Step 4: Manual Configuration (if needed)
If auto-detection fails, manually set the Tesseract path:

1. Find the Tesseract path in Pella App console:
   ```bash
   which tesseract
   # or
   whereis tesseract
   ```

2. Add to your `.env` file:
   ```
   TESSERACT_CMD=/path/to/tesseract
   ```

3. Redeploy your bot

### Step 5: Test OCR
1. Start your bot
2. Send a photo with a license plate
3. Check logs for: `OCR extracted: '[plate_number]' from photo`

## Troubleshooting

### Issue: "Tesseract not found — OCR feature will be unavailable"
**Solution:**
- Verify the Tesseract addon is enabled in Pella App
- Check logs to see which paths were searched
- Set `TESSERACT_CMD` manually if auto-detection fails
- Contact Pella App support if addon is not working

### Issue: OCR returns None or incorrect text
**Solution:**
- Ensure the photo is clear and well-lit
- Check that the license plate uses supported characters (A-Z, 0-9)
- Review logs for specific OCR errors

### Issue: Bot crashes when processing photos
**Solution:**
- Check logs for specific error messages
- Ensure Tesseract language data is installed
- Verify the photo format is supported (JPG, PNG)

## Environment Variables

Required for Pella App deployment:
```
BOT_TOKEN=your_bot_token_here
SAAS_ADMIN_ID=your_telegram_id_here
SAAS_ADMIN_LOGIN=admin
SAAS_ADMIN_PASSWORD=your_secure_password_here
SESSION_TTL_HOURS=168
TESSERACT_CMD=/path/to/tesseract  # Optional, only if auto-detection fails
```

## Deployment Checklist

- [ ] Enable Tesseract OCR addon in Pella App
- [ ] Configure all required environment variables
- [ ] Deploy bot to Pella App
- [ ] Check logs for "Tesseract found" message
- [ ] Test OCR with a sample photo
- [ ] Verify license plate extraction works correctly
