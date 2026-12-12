
import sys
import random
import datetime
import json
import os
import html

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTextBrowser,
    QLineEdit,
    QPushButton,
    QLabel
)

from PySide6.QtCore import Qt


# NOVA AI - Version 2.0

BOT_NAME = "NOVA"
MEMORY_FILE = "memory.json"


# -------------------------
# MEMORY SYSTEM
# -------------------------

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            pass

    return {"name": None}


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, ensure_ascii=False, indent=4)


memory = load_memory()


# -------------------------
# NOVA AI BRAIN
# -------------------------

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


# -------------------------
# MAIN WINDOW
# -------------------------

class NOVAWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NOVA AI")
        self.resize(900, 650)

        self.setLayoutDirection(Qt.RightToLeft)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #11111b;
            }

            QLabel {
                color: white;
            }

            QTextBrowser {
                background-color: #191926;
                color: #ffffff;
                border: 1px solid #303044;
                border-radius: 12px;
                padding: 15px;
                font-size: 15px;
            }

            QLineEdit {
                background-color: #222235;
                color: white;
                border: 1px solid #454563;
                border-radius: 10px;
                padding: 13px;
                font-size: 15px;
            }

            QPushButton {
                background-color: #7555e8;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 12px 25px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #896fff;
            }
        """)

        # Main Widget
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(25, 20, 25, 20)
        layout.setSpacing(15)

        # Header
        header = QLabel("NOVA  |  هوش مصنوعی شخصی من")
        header.setStyleSheet("""
            font-size: 23px;
            font-weight: bold;
            color: #a78bfa;
            padding: 10px;
        """)

        layout.addWidget(header)

        # Chat Box
        self.chat = QTextBrowser()
        self.chat.setOpenExternalLinks(True)
        self.chat.setLayoutDirection(Qt.RightToLeft)

        layout.addWidget(self.chat)

        # Input Area
        input_layout = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("پیامت رو برای NOVA بنویس...")
        self.input.setAlignment(Qt.AlignRight)
        self.input.setLayoutDirection(Qt.RightToLeft)

        self.input.returnPressed.connect(self.send_message)

        send_button = QPushButton("ارسال")
        send_button.clicked.connect(self.send_message)

        input_layout.addWidget(self.input)
        input_layout.addWidget(send_button)

        layout.addLayout(input_layout)

        # Welcome Message
        self.add_bot_message(
            "سلام! من NOVA هستم. خوشحالم که اینجایی!"
        )

    # -------------------------
    # CHAT FUNCTIONS
    # -------------------------

    def add_user_message(self, message):

        safe_message = html.escape(message)

        self.chat.append(f"""
            <div dir="rtl" style="
                text-align: right;
                margin: 15px;
                padding: 12px;
                background-color: #292940;
                border-radius: 10px;
                color: white;
            ">
                <b>شما:</b><br>
                {safe_message}
            </div>
        """)

        self.chat.verticalScrollBar().setValue(
            self.chat.verticalScrollBar().maximum()
        )

    def add_bot_message(self, message):

        safe_message = html.escape(message)

        self.chat.append(f"""
            <div dir="rtl" style="
                text-align: right;
                margin: 15px;
                padding: 12px;
                background-color: #24213b;
                border-radius: 10px;
                color: #c4b5fd;
            ">
                <b><span dir="ltr">NOVA:</span></b><br>
                {safe_message}
            </div>
        """)

        self.chat.verticalScrollBar().setValue(
            self.chat.verticalScrollBar().maximum()
        )

    # -------------------------
    # SEND MESSAGE
    # -------------------------

    def send_message(self):

        user_message = self.input.text().strip()

        if not user_message:
            return

        self.add_user_message(user_message)

        self.input.clear()

        if user_message.lower() in ["exit", "خروج"]:
            self.add_bot_message("خداحافظ! منتظر برگشتنت هستم.")
            self.input.setEnabled(False)
            return

        response = think(user_message)

        self.add_bot_message(response)


# -------------------------
# START NOVA
# -------------------------

if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setLayoutDirection(Qt.RightToLeft)

    window = NOVAWindow()
    window.show()

    sys.exit(app.exec())
