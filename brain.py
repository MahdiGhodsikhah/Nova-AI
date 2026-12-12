# NOVA AI - Brain & Logic
# -------------------------

import datetime
from memory import memory, save_memory
from personality import (
    get_greeting,
    get_goodbye,
    get_unknown_response,
    get_introduction
)


def think(message):
    """پردازش پیام و تولید پاسخ"""
    
    message_lower = message.lower().strip()

    # سلام
    if "سلام" in message_lower:
        return get_greeting()

    # اسم ربات
    elif "اسمت چیه" in message_lower:
        return get_introduction()

    # ساعت
    elif "ساعت" in message_lower:
        now = datetime.datetime.now()
        return f"ساعت فعلی: {now.strftime('%H:%M:%S')}"

    # ذخیره اسم کاربر
    elif "اسم من" in message_lower:
        name = message_lower.replace("اسم من", "").strip()

        if name:
            memory["name"] = name
            save_memory(memory)
            return f"خوشبختم {name}! اسمت رو به خاطر سپردم."

    # یادآوری اسم کاربر
    elif "من کی هستم" in message_lower:
        if memory["name"]:
            return f"تو {memory['name']} هستی!"
        return "هنوز اسمت رو بهم نگفتی!"

    # خداحافظ
    elif "خداحافظ" in message_lower:
        return get_goodbye()

    # پاسخ پیش‌فرض
    else:
        return get_unknown_response()
