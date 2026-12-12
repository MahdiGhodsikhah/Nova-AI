
# NOVA AI - Graphical User Interface
# -------------------------

import sys
import html

from PySide6.QtWidgets import (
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

from brain import think
from personality import get_welcome_message


class NOVAWindow(QMainWindow):
    """پنجره اصلی NOVA"""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NOVA AI")
        self.resize(900, 650)

        self.setLayoutDirection(Qt.RightToLeft)

        self._setup_styles()
        self._setup_ui()

    def _setup_styles(self):
        """تنظیم استایل‌های رابط کاربری"""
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

    def _setup_ui(self):
        """ساخت رابط کاربری"""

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
        self.add_bot_message(get_welcome_message())

    def add_user_message(self, message):
        """نمایش پیام کاربر"""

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
        """نمایش پیام ربات"""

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

    def send_message(self):
        """ارسال پیام و دریافت پاسخ"""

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

