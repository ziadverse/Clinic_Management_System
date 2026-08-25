import sys
from PySide6.QtWidgets import QApplication
from auth_windows.auth import AuthWindow

app = QApplication(sys.argv)
window = AuthWindow()
window.show()
sys.exit(app.exec())