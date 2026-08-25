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
from dashboard_sidebar import SideBar

# ============================================================
# SECRETARY DASHBOARD
# ============================================================

class SecretaryDashboard(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Dr. Amer Yousef Clinic")
        self.resize(1200, 700)

        # Main layout:
        #
        # Sidebar | Content
        #
        main_layout = QHBoxLayout(self)


        # ----------------------------------------------------
        # SIDEBAR
        # ----------------------------------------------------

        sidebar = SideBar()


        # ----------------------------------------------------
        # CONTENT AREA
        # ----------------------------------------------------

        content = QWidget()

        content.setStyleSheet("""
            background-color: #F8FAFC;
        """)


        # ----------------------------------------------------
        # PUT SIDEBAR AND CONTENT SIDE BY SIDE
        # ----------------------------------------------------

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)