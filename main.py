
import random
import datetime
import json
import os
import sys
import arabic_reshaper
from bidi.algorithm import get_display

# UTF-8
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# NOVA AI - Version 1.1

BOT_NAME = "NOVA"
MEMORY_FILE = "memory.json"


# نمایش صحیح زبان فارسی
def persian_print(text):
    reshaped_text = arabic_reshaper.reshape(str(text))
    final_text = get_display(reshaped_text, base_dir="R")
    print(final_text)


# بارگذاری حافظه
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {"name": None}


# ذخیره حافظه
def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, ensure_ascii=False, indent=4)


memory = load_memory()


# پاسخ های NOVA
def think(message):
    message = message.lower().strip()

    if "سلام" in message:
        return random.choice([
            "سلام! خوش اومدی!",
            "درود! چطور می‌تونم کمکت کنم؟",
            "سلام رفیق! آماده‌ام."
        ])

    elif "اسمت چیه" in message:
        return "من NOVA هستم، دستیار هوشمند تو!"

    elif "ساعت" in message:
        now = datetime.datetime.now()
        return f"ساعت فعلی: {now.strftime('%H:%M:%S')}"

    elif "اسم من" in message:
        name = message.replace("اسم من", "").strip()

        if name:
            memory["name"] = name
            save_memory(memory)
            return f"خوشبختم {name}! اسمت رو به خاطر سپردم."

    elif "من کی هستم" in message:
        if memory["name"]:
            return f"تو {memory['name']} هستی!"

        return "هنوز اسمت رو بهم نگفتی!"

    elif "خداحافظ" in message:
        return "فعلاً! منتظر برگشتنت هستم."

    else:
        return random.choice([
            "جالبه! بیشتر برام توضیح بده.",
            "دارم به حرفت فکر می‌کنم!",
            "هنوز این موضوع رو یاد نگرفتم!",
            "می‌تونی جور دیگه‌ای بیانش کنی؟"
        ])


# شروع NOVA
print("=" * 40)
print("       NOVA AI SYSTEM")
print("       Version 1.1")
print("=" * 40)

print()
print("NOVA: ", end="")
persian_print("سلام! من آماده‌ام.")


# حلقه اصلی
while True:

    user = input("\nYOU: ")

    if user.lower().strip() in ["exit", "خروج"]:
        print("NOVA: ", end="")
        persian_print("خداحافظ!")
        break

    response = think(user)

    print("NOVA: ", end="")
    persian_print(response)
