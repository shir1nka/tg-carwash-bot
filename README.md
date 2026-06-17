# Telegram Car Wash Bot

A Telegram bot for managing car wash business operations. Built with aiogram 3.

## Features

- Role-based access (Admin / Employee)
- Order workflow management (Pending → In Progress → Completed)
- Anti-fraud measures (employees can only advance their own orders)
- Shift tracking with cash/card/transfer logging
- Dynamic pricing by vehicle type
- Excel report generation
- Employee rating system
- Docker support

## Tech Stack

- **Framework:** aiogram 3 (Python async Telegram bot)
- **Database:** aiosqlite (SQLite)
- **Scheduler:** APScheduler
- **Reports:** openpyxl (Excel)
- **OCR:** pytesseract
- **Infrastructure:** Docker

## Getting Started

```bash
pip install -r requirements.txt
cp .env.example .env  # add your bot token
python bot.py
```

Or with Docker:

```bash
docker build -t tg-carwash-bot .
docker run tg-carwash-bot
```

## License

MIT
