import os
import datetime
import inspect
import requests

LOG_DIR = "log_files"
ERROR_LOG = os.path.join(LOG_DIR, "errors.log")
WARNING_LOG = os.path.join(LOG_DIR, "warnings.log")
INFO_LOG = os.path.join(LOG_DIR, "info.log")

MAX_SIZE_MB = 50
SIX_MONTHS = datetime.timedelta(days=183)

def _get_telegram_config():
    try:
        from config_parser import load_config
        config = load_config('config.txt')
        return config.get('TELEGRAM_TOKEN'), config.get('ADMIN_ID')
    except Exception:
        return None, None

def _send_telegram_error(message):
    token, admin_id = _get_telegram_config()
    if not token or not admin_id:
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": admin_id, "text": f"🚨 <b>Xato!</b>\n\n{message}", "parse_mode": "HTML"},
            timeout=10
        )
    except Exception:
        pass

def ensure_log_dir():
    os.makedirs(LOG_DIR, exist_ok=True)

def trim_old_logs(file_path):
    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    if size_mb < MAX_SIZE_MB:
        return

    cutoff = datetime.datetime.now() - SIX_MONTHS
    kept_lines = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                date_str = line.split(" | ")[0].strip()
                line_date = datetime.datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
                if line_date >= cutoff:
                    kept_lines.append(line)
            except Exception:
                kept_lines.append(line)

    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(kept_lines)

def log_entry(file_path, level, message):
    ensure_log_dir()
    if os.path.exists(file_path):
        trim_old_logs(file_path)

    caller = inspect.stack()[2]
    file_name = os.path.basename(caller.filename)
    line = caller.lineno
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"{now} | {file_name} | {line} | {level} | {message}\n"

    try:
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(log_line)
    except Exception:
        pass

def log_error(exception):
    level = type(exception).__name__
    message = str(exception)
    log_entry(ERROR_LOG, level, message)
    _send_telegram_error(f"{level}: {message}")

def log_warning(message):
    log_entry(WARNING_LOG, "WARNING", message)

def log_info(message):
    log_entry(INFO_LOG, "INFO", message)
