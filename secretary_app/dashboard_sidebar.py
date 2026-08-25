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
from PySide6.QtGui import QPixmap


class SideBar(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName('sidebar')

        # Keeping the sidebar width fixed
        self.setFixedWidth(240)

        # Creating the UI
        self.setup_UI()

        # Applying styles
        self.apply_styles()

    def create_navigation_button(self, icon, text, arrow=None):
        # The button is a container
        button = QPushButton()

        # Setting the height of every navigation button
        button.setFixedHeight(46)

        # Making it expand horizontally to fill the sidebar.
        button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # Setting the layout inside the button
        button_layout = QHBoxLayout(button)

        # Internal padding of the button
        button_layout.setContentsMargins(
            14, # left
            0,  # top
            12, # right
            0   # bottom
        )

        # Setting space between icon and text in the button
        button_layout.setSpacing(12)

        # Icon
        icon_label = QLabel(icon)
        icon_label.setObjectName("navIcon")

        # Giving icon a fixed width so all texts start at the same horizontal position
        icon_label.setFixedWidth(22)

        # Centering the icon inside its 22px area.
        icon_label.setAlignment(Qt.AlignCenter)

        # Text
        text_label = QLabel(text)
        text_label.setObjectName("navText")

        # Adding Icon + Text
        button_layout.addWidget(icon_label)
        button_layout.addWidget(text_label)

        # Only New Visit has an arrow.
        if arrow:
            button_layout.addStretch()

            arrow_label = QLabel(arrow)
            arrow_label.setObjectName("arrow")
            arrow_label.setAlignment(Qt.AlignCenter)

            button_layout.addWidget(arrow_label)

        return button

    def apply_styles(self):
        self.setStyleSheet("""
            /* =================================================
               SIDEBAR
               ================================================= */
            #sidebar {
                background-color: #FFFFFF;
                border-right: 1px solid #E6EAF0;
            }

            /* =================================================
               LOGO
               ================================================= */
            #logo {
                border-radius: 10px;
            }

            /* =================================================
               CLINIC NAME
               ================================================= */
            #clinicName {
                color: #1F2937;
                font-size: 15px;
                font-weight: 700;
            }

            /* =================================================
               ALL NAVIGATION BUTTONS
               ================================================= */
            QPushButton {
                background-color: transparent;
                border: none;
                border-radius: 10px;
                text-align: left;
            }

            #navIcon {
                color: #667085;
                font-size: 18px;
            }

            #navText {
                color: #475467;
                font-size: 14px;
                font-weight: 500;
            }

            #arrow {
                color: #667085;
                font-size: 16px;
            }

            QPushButton:hover {
                background-color: #F4F7FC;
            }

            QPushButton:hover #navIcon {
                color: #4A78E8;
            }

            QPushButton:hover #navText {
                color: #1F2937;
            }

            /* =================================================
               ACTIVE / SELECTED BUTTON
               ================================================= */
            #activeButton {
                background-color: #D7E3FC;
            }

            #activeButton #navIcon {
                color: #4A78E8;
                font-weight: bold;
            }

            #activeButton #navText {
                color: #3568D4;
                font-weight: 700;
            }

            /* =================================================
               LOGOUT
               ================================================= */
            #logoutButton #navIcon {
                color: #667085;
            }

            #logoutButton #navText {
                color: #475467;
            }

            #logoutButton:hover {
                background-color: #FEF2F2;
            }

            #logoutButton:hover #navIcon {
                color: #DC2626;
            }

            #logoutButton:hover #navText {
                color: #DC2626;
            }
        """)

    def setup_UI(self):
        sidebar_layout = QVBoxLayout(self)
        sidebar_layout.setContentsMargins(16, 20, 16, 20)
        sidebar_layout.setSpacing(8)

        # Header
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        self.logo = QLabel()
        self.logo.setObjectName("logo")

        pixmap = QPixmap("assets/logo.png")
        self.logo.setPixmap(pixmap)
        self.logo.setScaledContents(True)
        self.logo.setFixedSize(42, 42)

        self.clinic_name = QLabel("Dr. Amer Yousef Clinic")
        self.clinic_name.setObjectName("clinicName")

        header_layout.addWidget(self.logo)
        header_layout.addWidget(self.clinic_name)

        sidebar_layout.addLayout(header_layout)
        sidebar_layout.addSpacing(20)

        # Navigation Buttons
        self.queues_button = self.create_navigation_button("◉", "Queues")
        self.queues_button.setObjectName("activeButton")

        self.new_visit_button = self.create_navigation_button(
            "▣", "New visit", "⌄"
        )
        self.new_visit_button.setObjectName("newVisitButton")

        self.search_patient_button = self.create_navigation_button(
            "⌕", "Search patient"
        )
        self.search_patient_button.setObjectName("searchPatientButton")

        self.visits_button = self.create_navigation_button(
            "◷", "Visits and Records"
        )
        self.visits_button.setObjectName("visitsButton")

        self.daily_reports_button = self.create_navigation_button(
            "▤", "Daily reports"
        )
        self.daily_reports_button.setObjectName("dailyReportsButton")

        sidebar_layout.addWidget(self.queues_button)
        sidebar_layout.addWidget(self.new_visit_button)
        sidebar_layout.addWidget(self.search_patient_button)
        sidebar_layout.addWidget(self.visits_button)
        sidebar_layout.addWidget(self.daily_reports_button)
        sidebar_layout.addStretch()

        # Logout Button
        self.logout_button = self.create_navigation_button("↪", "Logout")
        self.logout_button.setObjectName("logoutButton")
        sidebar_layout.addWidget(self.logout_button)