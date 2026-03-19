import os

TXT_DIR = "txt_files"

def load_config(file_name):
    config = {}
    file_path = os.path.join(TXT_DIR, file_name)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if '=' in line and not line.strip().startswith('#'):
                    key, value = line.strip().split('=', 1)
                    config[key.strip()] = value.strip()
    except Exception:
        pass
    return config
