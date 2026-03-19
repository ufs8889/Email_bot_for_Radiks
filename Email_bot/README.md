# 📧 Email to Telegram Bot

A lightweight Python bot that monitors an email inbox via **IMAP IDLE** and instantly forwards new emails to a Telegram channel. Uses a hybrid approach (IMAP IDLE + polling fallback) to ensure no emails are missed.

---

## ✨ Features

- ⚡ **Instant delivery** — IMAP IDLE push notifications, no delays
- 🔁 **Fallback polling** — checks every 60 seconds in case IDLE misses a signal
- 🔒 **No duplicates** — tracks sent email UIDs to prevent double-sending
- 🪵 **Smart logging** — separate logs for info, warnings, and errors
- 🧹 **Auto log cleanup** — trims entries older than 6 months when log exceeds 50 MB
- 🚨 **Error alerts** — sends a Telegram message to admin when an error occurs
- 🖥️ **Windows Service support** — runs as a background service via NSSM

---

## 📁 Project Structure

```
email_bot/
├── main.py              # Entry point
├── email_reader.py      # IMAP IDLE logic & Telegram message formatter
├── telegram_sender.py   # Sends messages to Telegram channel
├── logger.py            # Logging with auto-cleanup
├── config_parser.py     # Reads config.txt
├── txt_files/
│   └── config.txt       # Configuration file (credentials, settings)
└── log_files/           # Auto-created log directory
    ├── info.log
    ├── warnings.log
    └── errors.log
```

---

## ⚙️ Configuration

Edit `txt_files/config.txt`:

```ini
# Email settings
EMAIL_SERVER=mail.example.com
EMAIL_LOGIN=your@email.com
EMAIL_PASSWORD=your_password

# Telegram settings
TELEGRAM_TOKEN=your_bot_token      # Get from @BotFather
CHANNEL_ID=@your_channel           # Channel username or ID
ADMIN_ID=123456789                 # Your personal Telegram ID (for error alerts)

# Timing (optional)
IDLE_TIMEOUT=60                    # IMAP IDLE refresh interval in seconds
POLL_INTERVAL=60                   # Fallback polling interval in seconds
```

> 💡 Get your `ADMIN_ID` by messaging [@userinfobot](https://t.me/userinfobot) on Telegram.

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/email-telegram-bot.git
cd email-telegram-bot
```

### 2. Install dependencies

```bash
pip install imap-tools requests
```

### 3. Configure

Fill in your credentials in `txt_files/config.txt`.

### 4. Run

```bash
python main.py
```

---

## 🖥️ Running as a Windows Service (NSSM)

To keep the bot running in the background and auto-start on reboot:

**1. Download [NSSM](https://nssm.cc/download)** and place `nssm.exe` in `C:\nssm\`

**2. Open CMD as Administrator and install the service:**

```cmd
C:\nssm\nssm.exe install EmailBot
```

Fill in the NSSM window:
| Field | Value |
|---|---|
| Path | `C:\path\to\python.exe` |
| Startup directory | `C:\path\to\email_bot\` |
| Arguments | `main.py` |

**3. Start the service:**

```cmd
C:\nssm\nssm.exe start EmailBot
```

**Useful commands:**

```cmd
C:\nssm\nssm.exe stop EmailBot      # Stop
C:\nssm\nssm.exe restart EmailBot   # Restart
C:\nssm\nssm.exe remove EmailBot confirm  # Uninstall
```

> ✅ The service will automatically restart after a server reboot.

---

## 📨 Telegram Message Format

```
❗️ Subject of the email

Body of the email message...
```

---

## 📋 Requirements

- Python 3.8+
- `imap-tools`
- `requests`
- An email account with IMAP access enabled
- A Telegram bot token and channel

---

## ⚠️ Notes

- Make sure your email server supports **IMAP IDLE** for instant notifications
- The bot must be added as an **admin** to the Telegram channel
- Logs are stored in `log_files/` and automatically cleaned up when they exceed 50 MB
