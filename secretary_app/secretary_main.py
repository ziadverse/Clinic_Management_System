from secretary_dashboard import SecretaryDashboard
import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QSizePolicy,
)

app = QApplication(sys.argv)

window = SecretaryDashboard()

window.show()

sys.exit(app.exec())