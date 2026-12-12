# NOVA AI - Main Entry Point
# -------------------------

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from gui import NOVAWindow


def main():
    """اجرای برنامه NOVA"""
    
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.RightToLeft)

    window = NOVAWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
