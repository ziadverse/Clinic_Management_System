import re

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QPushButton, QMessageBox, QFrame, QStackedWidget
)
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import Qt


class AuthWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Clinic Management System")
        self.setMinimumSize(420, 640)
        self.setWindowIcon(QIcon("resources/icons/logo.png"))

        self.setStyleSheet("""
            QWidget {
                background-color: #F4F9FB;
                font-family: Segoe UI;
            }
            QFrame#card {
                background-color: white;
                border-radius: 16px;
                border: 1px solid #E3ECEF;
            }
            QLabel#title {
                font-size: 22px;
                font-weight: 700;
                color: #17232A;
            }
            QLabel#subtitle {
                font-size: 13px;
                color: #7A8C94;
            }
            QLabel#fieldLabel {
                font-size: 12px;
                font-weight: 600;
                color: #23343B;
            }
            QLabel#errorLabel {
                font-size: 11px;
                color: #C0392B;
                min-height: 14px;
            }
            QLineEdit, QComboBox {
                background-color: white;
                border: 1px solid #D7E3E8;
                border-radius: 8px;
                padding: 10px 12px;
                font-size: 13px;
                color: #23343B;
            }
            QLineEdit:focus, QComboBox:focus {
                border: 1px solid #0C7FA6;
            }
            QPushButton#primaryButton {
                background-color: #0C7FA6;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 13px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton#primaryButton:hover {
                background-color: #0A6B8C;
            }
            QPushButton#primaryButton:pressed {
                background-color: #095A76;
            }
            QPushButton#tabActive {
                background-color: #0C7FA6;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton#tabInactive {
                background-color: #EEF3F5;
                color: #23343B;
                border: none;
                border-radius: 10px;
                padding: 10px;
                font-size: 13px;
                font-weight: 600;
            }
        """)

        self.card = QFrame()
        self.card.setObjectName("card")
        self.card.setFixedWidth(360)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(36, 36, 36, 36)
        card_layout.setSpacing(4)

        logo_label = QLabel()
        logo_pixmap = QPixmap("resources/icons/logo.png")
        logo_label.setPixmap(
            logo_pixmap.scaled(80, 80, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        logo_label.setAlignment(Qt.AlignCenter)

        title = QLabel("Dr. Amer Yousef")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Orthopedic Consultant")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        self.login_tab_button = QPushButton("Login")
        self.login_tab_button.setObjectName("tabActive")
        self.login_tab_button.clicked.connect(self.show_login_tab)

        self.register_tab_button = QPushButton("Register")
        self.register_tab_button.setObjectName("tabInactive")
        self.register_tab_button.clicked.connect(self.show_register_tab)

        tab_row = QHBoxLayout()
        tab_row.setSpacing(10)
        tab_row.addWidget(self.login_tab_button)
        tab_row.addWidget(self.register_tab_button)

        self.stacked_forms = QStackedWidget()
        self.stacked_forms.addWidget(self.build_login_form())
        self.stacked_forms.addWidget(self.build_register_form())

        card_layout.addWidget(logo_label)
        card_layout.addSpacing(10)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(20)
        card_layout.addLayout(tab_row)
        card_layout.addSpacing(20)
        card_layout.addWidget(self.stacked_forms)

        self.card.setLayout(card_layout)

        centering_row = QHBoxLayout()
        centering_row.addStretch()
        centering_row.addWidget(self.card)
        centering_row.addStretch()

        outer_layout = QVBoxLayout()
        outer_layout.addStretch()
        outer_layout.addLayout(centering_row)
        outer_layout.addStretch()

        self.setLayout(outer_layout)

    def show_login_tab(self):
        self.stacked_forms.setCurrentIndex(0)
        self.login_tab_button.setObjectName("tabActive")
        self.register_tab_button.setObjectName("tabInactive")
        self.login_tab_button.setStyle(self.login_tab_button.style())
        self.register_tab_button.setStyle(self.register_tab_button.style())
        self.style().unpolish(self.login_tab_button)
        self.style().polish(self.login_tab_button)
        self.style().unpolish(self.register_tab_button)
        self.style().polish(self.register_tab_button)

    def show_register_tab(self):
        self.stacked_forms.setCurrentIndex(1)
        self.login_tab_button.setObjectName("tabInactive")
        self.register_tab_button.setObjectName("tabActive")
        self.style().unpolish(self.login_tab_button)
        self.style().polish(self.login_tab_button)
        self.style().unpolish(self.register_tab_button)
        self.style().polish(self.register_tab_button)

    def build_login_form(self):
        form = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        username_label = QLabel("Username")
        username_label.setObjectName("fieldLabel")
        self.login_username_input = QLineEdit()
        self.login_username_input.setPlaceholderText("Enter your username")

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")
        self.login_password_input = QLineEdit()
        self.login_password_input.setPlaceholderText("Enter your password")
        self.login_password_input.setEchoMode(QLineEdit.Password)

        login_button = QPushButton("Login")
        login_button.setObjectName("primaryButton")
        login_button.clicked.connect(self.handle_login)

        layout.addWidget(username_label)
        layout.addWidget(self.login_username_input)
        layout.addSpacing(12)
        layout.addWidget(password_label)
        layout.addWidget(self.login_password_input)
        layout.addSpacing(20)
        layout.addWidget(login_button)

        form.setLayout(layout)
        return form

    def build_register_form(self):
        form = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        username_label = QLabel("Username")
        username_label.setObjectName("fieldLabel")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Choose a username")
        self.username_input.textChanged.connect(self.validate_username)
        self.username_error = QLabel("")
        self.username_error.setObjectName("errorLabel")

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Choose a password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.textChanged.connect(self.validate_password)
        self.password_error = QLabel("")
        self.password_error.setObjectName("errorLabel")

        confirm_label = QLabel("Confirm password")
        confirm_label.setObjectName("fieldLabel")
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Re-enter your password")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.textChanged.connect(self.validate_confirm_password)
        self.confirm_password_error = QLabel("")
        self.confirm_password_error.setObjectName("errorLabel")

        role_label = QLabel("Role")
        role_label.setObjectName("fieldLabel")
        self.role_dropdown = QComboBox()
        self.role_dropdown.addItems(["Select role", "Doctor", "Secretary", "Xray Tech", "Admin"])

        register_button = QPushButton("Create account")
        register_button.setObjectName("primaryButton")
        register_button.clicked.connect(self.handle_register)

        layout.addWidget(username_label)
        layout.addWidget(self.username_input)
        layout.addWidget(self.username_error)
        layout.addSpacing(6)

        layout.addWidget(password_label)
        layout.addWidget(self.password_input)
        layout.addWidget(self.password_error)
        layout.addSpacing(6)

        layout.addWidget(confirm_label)
        layout.addWidget(self.confirm_password_input)
        layout.addWidget(self.confirm_password_error)
        layout.addSpacing(6)

        layout.addWidget(role_label)
        layout.addWidget(self.role_dropdown)
        layout.addSpacing(16)
        layout.addWidget(register_button)

        form.setLayout(layout)
        return form

    def validate_username(self):
        username = self.username_input.text()
        if " " in username:
            self.username_error.setText("Username cannot contain spaces.")
            return False
        self.username_error.setText("")
        return True

    def validate_password(self):
        password = self.password_input.text()

        has_letter = bool(re.search(r"[A-Za-z]", password))
        has_number = bool(re.search(r"[0-9]", password))
        has_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_\-]", password))

        if not (has_letter and has_number and has_special):
            self.password_error.setText(
                "Password must contain letters, numbers, and a special character."
            )
            self.validate_confirm_password()
            return False

        self.password_error.setText("")
        self.validate_confirm_password()
        return True

    def validate_confirm_password(self):
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()

        if confirm_password and password != confirm_password:
            self.confirm_password_error.setText("Passwords do not match.")
            return False

        self.confirm_password_error.setText("")
        return True

    def handle_register(self):
        username_ok = self.validate_username()
        password_ok = self.validate_password()
        confirm_ok = self.validate_confirm_password()

        username = self.username_input.text()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        role = self.role_dropdown.currentText()

        if not username or not password or not confirm_password:
            QMessageBox.warning(self, "Missing info", "Please fill in all fields.")
            return

        if role == "Select role":
            QMessageBox.warning(self, "Missing role", "Please select a role.")
            return

        if not (username_ok and password_ok and confirm_ok):
            QMessageBox.critical(
                self, "Invalid input",
                "Please fix the errors shown before creating the account."
            )
            return

        QMessageBox.information(self, "Success", f"Account created for {username} as {role}.")

    def handle_login(self):
        username = self.login_username_input.text()
        password = self.login_password_input.text()

        if not username or not password:
            QMessageBox.warning(self, "Missing info", "Please enter your username and password.")
            return

        QMessageBox.information(self, "Login", f"Attempting login for {username}.")