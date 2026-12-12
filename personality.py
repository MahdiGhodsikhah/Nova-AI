# NOVA AI - Personality & Responses
# -------------------------

import random


def get_greeting():
    """پاسخ‌های سلام"""
    return random.choice([
        "سلام! خوش اومدی!",
        "درود! چطور می‌تونم کمکت کنم؟",
        "سلام رفیق! آماده‌ام."
    ])


def get_goodbye():
    """پاسخ‌های خداحافظی"""
    return "فعلاً! منتظر برگشتنت هستم."


def get_unknown_response():
    """پاسخ‌های برای موارد ناشناخته"""
    return random.choice([
        "جالبه! بیشتر برام توضیح بده.",
        "دارم به حرفت فکر می‌کنم!",
        "هنوز این موضوع رو یاد نگرفتم!",
        "می‌تونی جور دیگه‌ای بیانش کنی؟"
    ])


def get_introduction():
    """معرفی NOVA"""
    return "من NOVA هستم، دستیار هوشمند تو!"


def get_welcome_message():
    """پیام خوش‌آمدگویی"""
    return "سلام! من NOVA هستم. خوشحالم که اینجایی!"
