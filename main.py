from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit
from Database import Database

class MyWindow(QWidget):

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Contacts")
        self.setGeometry(100, 100, 400, 320)

        self.phone_input = QLineEdit(self)
        self.phone_input.setGeometry(30, 30, 200, 30)
        self.phone_input.setPlaceholderText("Phone")

        self.load_button = QPushButton("Load", self)
        self.load_button.setGeometry(250, 30, 120, 30)
        self.load_button.clicked.connect(self.load_clicked)

        self.first_name_input = QLineEdit(self)
        self.first_name_input.setGeometry(30, 80, 200, 30)
        self.first_name_input.setPlaceholderText("First name")

        self.last_name_input = QLineEdit(self)
        self.last_name_input.setGeometry(30, 120, 200, 30)
        self.last_name_input.setPlaceholderText("Last name")

        self.age_input = QLineEdit(self)
        self.age_input.setGeometry(30, 160, 200, 30)
        self.age_input.setPlaceholderText("Age (optional)")

        self.add_button = QPushButton("Add", self)
        self.add_button.setGeometry(30, 210, 120, 30)
        self.add_button.clicked.connect(self.add_clicked)

        self.update_button = QPushButton("Update", self)
        self.update_button.setGeometry(160, 210, 120, 30)
        self.update_button.clicked.connect(self.update_clicked)

        self.message_label = QLabel("", self)
        self.message_label.setGeometry(30, 260, 340, 30)

    def load_clicked(self):
        phone = self.phone_input.text()
        contact = self.db.get_contact_from_phone(phone)
        if contact is None:
            self.message_label.setText("Contact not found")
            return
        first_name, last_name, age, phone = contact
        self.first_name_input.setText(first_name)
        self.last_name_input.setText(last_name)
        if age is None:
            self.age_input.setText("")
        else:
            self.age_input.setText(str(age))
        self.message_label.setText("Contact loaded")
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
            self.message_label.setText("Phone, first name and last name are required")
            return
        try:
            age = self.get_age()
        except ValueError:
            self.message_label.setText("Age must be a number")
            return
        if self.db.add_contact(first_name, last_name, phone, age):
            self.message_label.setText("Contact added")
        else:
            self.message_label.setText("A contact with this phone already exists")
    def update_clicked(self):
        phone = self.phone_input.text()
        first_name = self.first_name_input.text()
        last_name = self.last_name_input.text()
        if phone == "" or first_name == "" or last_name == "":
            self.message_label.setText("Phone, first name and last name are required")
            return
        try:
            age = self.get_age()
        except ValueError:
            self.message_label.setText("Age must be a number")
            return
        if self.db.update_contact(phone, first_name, last_name, age):
            self.message_label.setText("Contact updated")
        else:
            self.message_label.setText("Contact not found")

if __name__ == "__main__":
    app = QApplication()
    window = MyWindow(Database())
    window.show()
    app.exec()