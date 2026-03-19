import re
import time
from datetime import datetime
from imap_tools import MailBox, AND
from logger import log_error, log_info
from config_parser import load_config
from telegram_sender import send_to_channel

config = load_config('config.txt')

EMAIL_SERVER = config['EMAIL_SERVER']
EMAIL_LOGIN = config['EMAIL_LOGIN']
EMAIL_PASSWORD = config['EMAIL_PASSWORD']

IDLE_TIMEOUT = int(config.get('IDLE_TIMEOUT', 60))   # 60s da IDLE yangilanadi
POLL_INTERVAL = int(config.get('POLL_INTERVAL', 60)) # fallback: 60s da tekshirish

sent_uids = set()
last_poll_time = datetime.now()

def format_for_telegram(subject, body):
    if not body or body.strip() == "":
        body = "Matn yo'q"
    elif re.search(r'<[^>]+>', body):
        body = re.sub(r'<[^>]+>', ' ', body)
        body = re.sub(r'\s+', ' ', body).strip()

    body = body[:2000] + "..." if len(body) > 2000 else body
    subject = subject or "(Mavzu yo'q)"

    return f"<b>❗️ {subject}</b>\n\n{body}"

def process_unseen(mailbox):
    msgs = list(mailbox.fetch(AND(seen=False), mark_seen=False))
    for msg in msgs:
        uid = msg.uid
        if uid in sent_uids:
            continue
        text = format_for_telegram(msg.subject, msg.text or msg.html or "")
        success = send_to_channel(text)
        if success:
            sent_uids.add(uid)
            log_info(f"Yuborildi: {msg.subject} (UID: {uid})")

def watch_inbox():
    global last_poll_time
    while True:
        try:
            with MailBox(EMAIL_SERVER).login(EMAIL_LOGIN, EMAIL_PASSWORD) as mailbox:
                log_info("IMAP IDLE ulanish o'rnatildi")
                process_unseen(mailbox)  # ulanishda darhol tekshirish

                while True:
                    responses = mailbox.idle.wait(timeout=IDLE_TIMEOUT)

                    # IDLE signal kelsa — darhol tekshirish
                    if responses:
                        process_unseen(mailbox)

                    # Har POLL_INTERVAL sekundda ham tekshirish (fallback)
                    now = datetime.now()
                    if (now - last_poll_time).total_seconds() >= POLL_INTERVAL:
                        process_unseen(mailbox)
                        last_poll_time = now

        except Exception as e:
            log_error(e)
            time.sleep(10)
