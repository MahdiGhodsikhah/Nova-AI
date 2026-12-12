# NOVA AI - Memory System
# -------------------------

import json
import os
from config import MEMORY_FILE


def load_memory():
    """بارگذاری حافظه از فایل JSON"""
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            pass

    return {"name": None}


def save_memory(memory):
    """ذخیره حافظه در فایل JSON"""
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, ensure_ascii=False, indent=4)


# بارگذاری حافظه اولیه
memory = load_memory()
