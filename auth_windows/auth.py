import re

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QMessageBox,
    QFrame,
    QStackedWidget,
    QSizePolicy
)

from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtCore import Qt


class AuthWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Clinic Management System")
        self.setMinimumSize(500, 650)
        self.setWindowIcon(QIcon("resources/icons/logo.png"))

        self.setStyleSheet("""
            QWidget {
                background-color: #F7F9FA;
                font-family: Segoe UI;
            }

            QFrame#card {
                background-color: white;
                border: 1px solid #E1E5E8;
                border-radius: 16px;
            }

            QLabel#title {
                font-size: 26px;
                font-weight: 700;
                color: #123F55;
            }

            QLabel#subtitle {
                font-size: 15px;
                color: #777777;
            }

            QLabel#fieldLabel {
                font-size: 14px;
                font-weight: 600;
                color: #183F54;
            }

            QLabel#errorLabel {
                font-size: 12px;
                color: #D32F2F;
                min-height: 16px;
            }

            QLineEdit,
            QComboBox {
                background-color: white;
                border: 1px solid #D7DDE1;
                border-radius: 8px;
                padding: 11px 14px;
                font-size: 15px;
                color: #333333;
            }

            QLineEdit:focus,
            QComboBox:focus {
                border: 1px solid #1485A8;
            }

            QPushButton#primaryButton {
                background-color: #1485A8;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 13px;
                font-size: 15px;
                font-weight: 600;
            }

            QPushButton#primaryButton:hover {
                background-color: #107694;
            }

            QPushButton#tabActive {
                background-color: #1485A8;
                color: white;
                border: none;
                border-radius: 9px;
                padding: 11px;
                font-size: 14px;
                font-weight: 600;
            }

            QPushButton#tabInactive {
                background-color: #EEF1F3;
                color: #344B57;
                border: none;
                border-radius: 9px;
                padding: 11px;
                font-size: 14px;
                font-weight: 600;
            }

            QLabel#switchText {
                font-size: 13px;
                color: #666666;
            }

            QPushButton#switchButton {
                background-color: transparent;
                color: #1485A8;
                border: none;
                font-size: 13px;
                font-weight: 600;
            }

            QPushButton#switchButton:hover {
                color: #0C657E;
            }
        """)

        self.create_ui()

    # ---------------------------------------------------------
    # CREATE UI
    # ---------------------------------------------------------

    def create_ui(self):

        # Main layout
        outer_layout = QVBoxLayout()
        outer_layout.setContentsMargins(30, 25, 30, 25)

        # Card
        self.card = QFrame()
        self.card.setObjectName("card")

        self.card.setMaximumWidth(500)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(45, 35, 45, 35)
        card_layout.setSpacing(0)

        # -----------------------------------------------------
        # LOGO
        # -----------------------------------------------------

        logo_label = QLabel()

        logo_pixmap = QPixmap("resources/icons/logo.png")

        logo_pixmap = logo_pixmap.scaled(
            120,
            120,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        logo_label.setPixmap(logo_pixmap)
        logo_label.setAlignment(Qt.AlignCenter)

        card_layout.addWidget(logo_label)

        card_layout.addSpacing(12)

        # -----------------------------------------------------
        # TITLE
        # -----------------------------------------------------

        title = QLabel("Dr. Amer Yousef")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)

        card_layout.addWidget(title)

        card_layout.addSpacing(3)

        # -----------------------------------------------------
        # SUBTITLE
        # -----------------------------------------------------

        subtitle = QLabel("Orthopedic Consultant")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        card_layout.addWidget(subtitle)

        card_layout.addSpacing(25)

        # -----------------------------------------------------
        # LOGIN / REGISTER BUTTONS
        # -----------------------------------------------------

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

        card_layout.addLayout(tab_row)

        card_layout.addSpacing(25)

        # -----------------------------------------------------
        # FORMS
        # -----------------------------------------------------

        self.stacked_forms = QStackedWidget()

        self.stacked_forms.addWidget(
            self.build_login_form()
        )

        self.stacked_forms.addWidget(
            self.build_register_form()
        )

        card_layout.addWidget(self.stacked_forms)

        self.card.setLayout(card_layout)

        # Center card
        center_layout = QHBoxLayout()

        center_layout.addStretch()
        center_layout.addWidget(self.card)
        center_layout.addStretch()

        outer_layout.addStretch()
        outer_layout.addLayout(center_layout)
        outer_layout.addStretch()

        self.setLayout(outer_layout)

    # ---------------------------------------------------------
    # LOGIN FORM
    # ---------------------------------------------------------

    def build_login_form(self):

        form = QWidget()

        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Username
        username_label = QLabel("Username")
        username_label.setObjectName("fieldLabel")

        self.login_username_input = QLineEdit()
        self.login_username_input.setPlaceholderText(
            "Enter your username"
        )

        layout.addWidget(username_label)

        layout.addSpacing(7)

        layout.addWidget(self.login_username_input)

        layout.addSpacing(18)

        # Password
        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")

        self.login_password_input = QLineEdit()
        self.login_password_input.setPlaceholderText(
            "Enter your password"
        )

        self.login_password_input.setEchoMode(
            QLineEdit.Password
        )

        layout.addWidget(password_label)

        layout.addSpacing(7)

        layout.addWidget(self.login_password_input)

        layout.addSpacing(25)

        # Login button
        login_button = QPushButton("Login")
        login_button.setObjectName("primaryButton")

        login_button.clicked.connect(
            self.handle_login
        )

        layout.addWidget(login_button)

        layout.addSpacing(22)

        # Switch to register
        switch_layout = QHBoxLayout()

        switch_text = QLabel(
            "Don't have an account?"
        )

        switch_text.setObjectName("switchText")

        register_button = QPushButton("Register")
        register_button.setObjectName("switchButton")

        register_button.clicked.connect(
            self.show_register_tab
        )

        switch_layout.addStretch()
        switch_layout.addWidget(switch_text)
        switch_layout.addWidget(register_button)
        switch_layout.addStretch()

        layout.addLayout(switch_layout)

        form.setLayout(layout)

        return form

    # ---------------------------------------------------------
    # REGISTER FORM
    # ---------------------------------------------------------

    def build_register_form(self):

        form = QWidget()

        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # -----------------------------------------------------
        # USERNAME
        # -----------------------------------------------------

        username_label = QLabel("Username")
        username_label.setObjectName("fieldLabel")

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText(
            "Choose a username"
        )

        self.username_error = QLabel("")
        self.username_error.setObjectName("errorLabel")

        self.username_input.textChanged.connect(
            self.validate_username
        )

        layout.addWidget(username_label)

        layout.addSpacing(7)

        layout.addWidget(self.username_input)

        layout.addWidget(self.username_error)

        layout.addSpacing(10)

        # -----------------------------------------------------
        # PASSWORD
        # -----------------------------------------------------

        password_label = QLabel("Password")
        password_label.setObjectName("fieldLabel")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText(
            "Choose a password"
        )

        self.password_input.setEchoMode(
            QLineEdit.Password
        )

        self.password_error = QLabel("")
        self.password_error.setObjectName("errorLabel")

        self.password_input.textChanged.connect(
            self.validate_password
        )

        layout.addWidget(password_label)

        layout.addSpacing(7)

        layout.addWidget(self.password_input)

        layout.addWidget(self.password_error)

        layout.addSpacing(10)

        # -----------------------------------------------------
        # CONFIRM PASSWORD
        # -----------------------------------------------------

        confirm_label = QLabel("Confirm password")
        confirm_label.setObjectName("fieldLabel")

        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText(
            "Re-enter your password"
        )

        self.confirm_password_input.setEchoMode(
            QLineEdit.Password
        )

        self.confirm_password_error = QLabel("")
        self.confirm_password_error.setObjectName(
            "errorLabel"
        )

        self.confirm_password_input.textChanged.connect(
            self.validate_confirm_password
        )

        layout.addWidget(confirm_label)

        layout.addSpacing(7)

        layout.addWidget(self.confirm_password_input)

        layout.addWidget(self.confirm_password_error)

        layout.addSpacing(10)

        # -----------------------------------------------------
        # ROLE
        # -----------------------------------------------------

        role_label = QLabel("Role")
        role_label.setObjectName("fieldLabel")

        self.role_dropdown = QComboBox()

        self.role_dropdown.addItems([
            "Select role",
            "Doctor",
            "Secretary",
            "Xray Tech",
            "Admin"
        ])

        layout.addWidget(role_label)

        layout.addSpacing(7)

        layout.addWidget(self.role_dropdown)

        layout.addSpacing(25)

        # -----------------------------------------------------
        # CREATE ACCOUNT BUTTON
        # -----------------------------------------------------

        register_button = QPushButton(
            "Create account"
        )

        register_button.setObjectName(
            "primaryButton"
        )

        register_button.clicked.connect(
            self.handle_register
        )

        layout.addWidget(register_button)

        layout.addSpacing(22)

        # -----------------------------------------------------
        # SWITCH TO LOGIN
        # -----------------------------------------------------

        switch_layout = QHBoxLayout()

        switch_text = QLabel(
            "Already have an account?"
        )

        switch_text.setObjectName(
            "switchText"
        )

        login_button = QPushButton("Login")

        login_button.setObjectName(
            "switchButton"
        )

        login_button.clicked.connect(
            self.show_login_tab
        )

        switch_layout.addStretch()
        switch_layout.addWidget(switch_text)
        switch_layout.addWidget(login_button)
        switch_layout.addStretch()

        layout.addLayout(switch_layout)

        form.setLayout(layout)

        return form

    # ---------------------------------------------------------
    # SHOW LOGIN
    # ---------------------------------------------------------

    def show_login_tab(self):

        self.stacked_forms.setCurrentIndex(0)

        self.login_tab_button.setObjectName(
            "tabActive"
        )

        self.register_tab_button.setObjectName(
            "tabInactive"
        )

        self.refresh_button_style(
            self.login_tab_button
        )

        self.refresh_button_style(
            self.register_tab_button
        )

    # ---------------------------------------------------------
    # SHOW REGISTER
    # ---------------------------------------------------------

    def show_register_tab(self):

        self.stacked_forms.setCurrentIndex(1)

        self.login_tab_button.setObjectName(
            "tabInactive"
        )

        self.register_tab_button.setObjectName(
            "tabActive"
        )

        self.refresh_button_style(
            self.login_tab_button
        )

        self.refresh_button_style(
            self.register_tab_button
        )

    # ---------------------------------------------------------
    # REFRESH BUTTON STYLE
    # ---------------------------------------------------------

    def refresh_button_style(self, button):

        button.style().unpolish(button)
        button.style().polish(button)
        button.update()

    # ---------------------------------------------------------
    # USERNAME VALIDATION
    # ---------------------------------------------------------

    def validate_username(self):

        username = self.username_input.text()

        if " " in username:

            self.username_error.setText(
                "Username cannot contain spaces."
            )

            return False

        self.username_error.setText("")

        return True

    # ---------------------------------------------------------
    # PASSWORD VALIDATION
    # ---------------------------------------------------------

    def validate_password(self):

        password = self.password_input.text()

        has_letter = bool(
            re.search(r"[A-Za-z]", password)
        )

        has_number = bool(
            re.search(r"[0-9]", password)
        )

        has_special = bool(
            re.search(
                r"[!@#$%^&*(),.?\":{}|<>_\-]",
                password
            )
        )

        if not (
            has_letter
            and has_number
            and has_special
        ):

            self.password_error.setText(
                "Password must contain letters, numbers, "
                "and a special character."
            )

            return False

        self.password_error.setText("")

        # Also check confirmation
        self.validate_confirm_password()

        return True

    # ---------------------------------------------------------
    # CONFIRM PASSWORD VALIDATION
    # ---------------------------------------------------------

    def validate_confirm_password(self):

        password = self.password_input.text()

        confirm_password = (
            self.confirm_password_input.text()
        )

        if (
            confirm_password
            and password != confirm_password
        ):

            self.confirm_password_error.setText(
                "Passwords do not match."
            )

            return False

        self.confirm_password_error.setText("")

        return True

    # ---------------------------------------------------------
    # REGISTER
    # ---------------------------------------------------------

    def handle_register(self):

        username_ok = self.validate_username()

        password_ok = self.validate_password()

        confirm_ok = (
            self.validate_confirm_password()
        )

        username = self.username_input.text()

        password = self.password_input.text()

        confirm_password = (
            self.confirm_password_input.text()
        )

        role = self.role_dropdown.currentText()

        # Empty fields
        if (
            not username
            or not password
            or not confirm_password
        ):

            QMessageBox.warning(
                self,
                "Missing information",
                "Please fill in all fields."
            )

            return

        # Role
        if role == "Select role":

            QMessageBox.warning(
                self,
                "Missing role",
                "Please select a role."
            )

            return

        # Validation errors
        if not (
            username_ok
            and password_ok
            and confirm_ok
        ):

            QMessageBox.critical(
                self,
                "Invalid information",
                "Please fix the errors shown "
                "before creating the account."
            )

            return

        # Everything is valid
        QMessageBox.information(
            self,
            "Success",
            f"Account created for {username} "
            f"as {role}."
        )

    # ---------------------------------------------------------
    # LOGIN
    # ---------------------------------------------------------

    def handle_login(self):

        username = (
            self.login_username_input.text()
        )

        password = (
            self.login_password_input.text()
        )

        if not username or not password:

            QMessageBox.warning(
                self,
                "Missing information",
                "Please enter your username "
                "and password."
            )

            return

        QMessageBox.information(
            self,
            "Login",
            f"Attempting login for {username}."
        )
