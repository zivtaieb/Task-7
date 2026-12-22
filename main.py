from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
from Database import Database

class MyWindow(QWidget):

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Contacts")
        self.setMinimumSize(560, 580)
        self.resize(600, 620)
        self.setWindowFlags(self.windowFlags() | Qt.WindowCloseButtonHint)

        root = QVBoxLayout(self)
        root.setContentsMargins(32, 28, 32, 24)
        root.setSpacing(18)

        header = QLabel("Contacts")
        header.setObjectName("title")
        subtitle = QLabel("Find, add, or update a contact")
        subtitle.setObjectName("subtitle")
        root.addWidget(header)
        root.addWidget(subtitle)

        card = QFrame()
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 22, 24, 22)
        card_layout.setSpacing(16)

        phone_label = QLabel("Phone number")
        phone_label.setObjectName("fieldLabel")
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone")
        self.phone_input.setClearButtonEnabled(True)

        self.load_button = QPushButton("Find")
        self.load_button.setObjectName("loadButton")
        self.load_button.setCursor(Qt.PointingHandCursor)
        self.load_button.clicked.connect(self.load_clicked)

        phone_row = QHBoxLayout()
        phone_row.setSpacing(10)
        phone_row.addWidget(self.phone_input, 1)
        phone_row.addWidget(self.load_button)

        phone_container = QVBoxLayout()
        phone_container.setSpacing(7)
        phone_container.addWidget(phone_label)
        phone_container.addLayout(phone_row)
        card_layout.addLayout(phone_container)

        divider = QFrame()
        divider.setObjectName("divider")
        divider.setFrameShape(QFrame.HLine)
        card_layout.addWidget(divider)

        details_label = QLabel("Contact details")
        details_label.setObjectName("sectionLabel")
        card_layout.addWidget(details_label)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("First name")

        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Last name")

        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Age (optional)")
        self.age_input.setMaxLength(3)

        names_row = QHBoxLayout()
        names_row.setSpacing(10)
        names_row.addWidget(self.first_name_input)
        names_row.addWidget(self.last_name_input)

        card_layout.addLayout(names_row)
        card_layout.addWidget(self.age_input)

        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(10)

        self.add_button = QPushButton("Add contact")
        self.add_button.setObjectName("primaryButton")
        self.add_button.setCursor(Qt.PointingHandCursor)
        self.add_button.clicked.connect(self.add_clicked)

        self.update_button = QPushButton("Update")
        self.update_button.setObjectName("secondaryButton")
        self.update_button.setCursor(Qt.PointingHandCursor)
        self.update_button.clicked.connect(self.update_clicked)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("clearButton")
        self.clear_button.setCursor(Qt.PointingHandCursor)
        self.clear_button.clicked.connect(self.clear_clicked)

        buttons_row.addWidget(self.add_button)
        buttons_row.addWidget(self.update_button)
        buttons_row.addWidget(self.clear_button)
        card_layout.addLayout(buttons_row)
        root.addWidget(card)

        self.message_label = QLabel("Ready")
        self.message_label.setObjectName("status")
        self.message_label.setAlignment(Qt.AlignCenter)
        root.addWidget(self.message_label)

        self.phone_input.returnPressed.connect(self.load_clicked)

        self.setStyleSheet("""
            QWidget {
                background: #f4f6fb;
                color: #1f2937;
                font-family: "Segoe UI";
                font-size: 14px;
            }
            QLabel#title {
                background: transparent;
                font-size: 28px;
                font-weight: 700;
                color: #172033;
            }
            QLabel#subtitle {
                background: transparent;
                color: #6b7280;
                margin-top: -12px;
            }
            QFrame#card {
                background: #ffffff;
                border: 1px solid #e4e7ec;
                border-radius: 16px;
            }
            QLabel#fieldLabel, QLabel#sectionLabel {
                background: transparent;
                color: #344054;
                font-weight: 600;
            }
            QLabel#sectionLabel {
                font-size: 13px;
                letter-spacing: 1px;
            }
            QFrame#divider {
                max-height: 1px;
                background: #edf0f4;
                border: none;
            }
            QLineEdit {
                background: #f9fafb;
                border: 1px solid #d8dde6;
                border-radius: 8px;
                padding: 9px 12px;
                selection-background-color: #cbd8ff;
            }
            QLineEdit:focus {
                background: #ffffff;
                border: 2px solid #6475db;
                padding: 8px 11px;
            }
            QPushButton {
                border-radius: 8px;
                min-height: 38px;
                padding: 0 16px;
                font-weight: 600;
            }
            QPushButton#loadButton {
                background: #edf0ff;
                color: #4c5dc0;
                border: 1px solid #dbe1ff;
            }
            QPushButton#loadButton:hover {
                background: #dfe5ff;
            }
            QPushButton#primaryButton {
                background: #5b67d8;
                color: white;
                border: none;
            }
            QPushButton#primaryButton:hover {
                background: #4d58c2;
            }
            QPushButton#secondaryButton {
                background: #ffffff;
                color: #344054;
                border: 1px solid #d8dde6;
            }
            QPushButton#secondaryButton:hover {
                background: #f4f6fb;
            }
            QPushButton#clearButton {
                background: transparent;
                color: #7a8190;
                border: none;
            }
            QPushButton#clearButton:hover {
                color: #344054;
            }
            QLabel#status {
                background: #eef1f7;
                color: #667085;
                border-radius: 8px;
                padding: 9px 12px;
            }
        """)

    def set_status(self, message, success=True):
        color = "#eef8f2" if success else "#fff2f0"
        text_color = "#27764a" if success else "#b42318"
        self.message_label.setText(message)
        self.message_label.setStyleSheet(
            f"background: {color}; color: {text_color}; border-radius: 8px; padding: 9px 12px;"
        )

    def clear_clicked(self):
        self.phone_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.age_input.clear()
        self.set_status("Ready")

    def load_clicked(self):
        phone = self.phone_input.text()
        contact = self.db.get_contact_from_phone(phone)
        if contact is None:
            self.set_status("Contact not found", False)
            return
        first_name, last_name, age, phone = contact
        self.first_name_input.setText(first_name)
        self.last_name_input.setText(last_name)
        if age is None:
            self.age_input.setText("")
        else:
            self.age_input.setText(str(age))
        self.set_status("Contact loaded")
    def get_age(self):
        age_text = self.age_input.text()
        if age_text == "":
            return None
        return int(age_text)

    def add_clicked(self):
        phone = self.phone_input.text()
        first_name = self.first_name_input.text()
        last_name = self.last_name_input.text()
        if phone == "" or first_name == "" or last_name == "":
            self.set_status("Phone, first name and last name are required", False)
            return
        try:
            age = self.get_age()
        except ValueError:
            self.set_status("Age must be a number", False)
            return
        if self.db.add_contact(first_name, last_name, phone, age):
            self.set_status("Contact added")
        else:
            self.set_status("A contact with this phone already exists", False)
    def update_clicked(self):
        phone = self.phone_input.text()
        first_name = self.first_name_input.text()
        last_name = self.last_name_input.text()
        if phone == "" or first_name == "" or last_name == "":
            self.set_status("Phone, first name and last name are required", False)
            return
        try:
            age = self.get_age()
        except ValueError:
            self.set_status("Age must be a number", False)
            return
        if self.db.update_contact(phone, first_name, last_name, age):
            self.set_status("Contact updated")
        else:
            self.set_status("Contact not found", False)

if __name__ == "__main__":
    app = QApplication()
    window = MyWindow(Database())
    window.show()
    app.exec()