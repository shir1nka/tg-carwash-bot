<div align="center">
  <h1>🤖 Telegram Car Wash Bot</h1>
  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/aiogram_3-26A5E4?style=flat-square&logo=telegram&logoColor=white" />
    <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
    <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" />
    <img src="https://img.shields.io/badge/APScheduler-FF6F00?style=flat-square&logo=clockify&logoColor=white" />
  </p>
  <p><i>Full-featured Telegram bot for car wash business management</i></p>
</div>

---

A production-ready Telegram bot for managing car wash operations — role-based access, order workflow, shift tracking, dynamic pricing, and Excel reports. Built with aiogram 3.

## ✨ Features

- 🔐 **Role-based access** — Admin / Employee
- 📋 **Order workflow** — Pending → In Progress → Completed
- 🛡️ **Anti-fraud system** — employees can only manage their own orders
- 💰 **Shift tracking** — cash/card/transfer logging per shift
- 🚗 **Dynamic pricing** — pricing by vehicle type
- 📊 **Excel reports** — export data for accounting
- ⭐ **Employee ratings** — performance tracking
- 🐳 **Docker support** — one-command deploy
- 🔄 **Auto-backups** — scheduled database backups

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| **Framework** | aiogram 3 (Python async) |
| **Database** | aiosqlite |
| **Scheduler** | APScheduler |
| **Reports** | openpyxl (Excel) |
| **OCR** | pytesseract |
| **Infra** | Docker |

## 🚦 Getting Started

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

## 📄 License

MIT
