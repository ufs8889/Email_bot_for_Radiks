from email_reader import watch_inbox
from logger import log_info

if __name__ == "__main__":
    log_info("Bot ishga tushdi (IMAP IDLE rejimi)")
    watch_inbox()
