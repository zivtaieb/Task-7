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
    

        self.first_name_input = QLineEdit(self)
        self.first_name_input.setGeometry(30, 80, 200, 30)
        self.first_name_input.setPlaceholderText("First name")

        self.last_name_input = QLineEdit(self)
        self.last_name_input.setGeometry(30, 120, 200, 30)
        self.last_name_input.setPlaceholderText("Last name")

        self.age_input = QLineEdit(self)
        self.age_input.setGeometry(30, 160, 200, 30)
        self.age_input.setPlaceholderText("Age (optional)")

        self.message_label = QLabel("", self)
        self.message_label.setGeometry(30, 260, 340, 30)


if __name__ == "__main__":
    app = QApplication()
    window = MyWindow(Database())
    window.show()
    app.exec()