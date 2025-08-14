import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QVBoxLayout
from PyQt5.QtCore import Qt

class Lol(QWidget):
    def __init__(self):
        super().__init__()
        self.input_label = QLabel("Enter name",self)
        self.input_name = QLineEdit(self)
        self.button = QPushButton("Find",self)
        self.name_champ = QLabel(self)
        self.nickname = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Lol")
        vbox = QVBoxLayout()
        vbox.addWidget(self.input_label)
        vbox.addWidget(self.input_name)
        vbox.addWidget(self.button)
        vbox.addWidget(self.name_champ)
        vbox.addWidget(self.nickname)
        self.setLayout(vbox)
        self.input_name.setPlaceholderText("Enter name")
        self.input_label.setObjectName("input_label")
        self.input_name.setObjectName("input_name")
        self.button.setObjectName("button")
        self.name_champ.setObjectName("name_champ")
        self.nickname.setObjectName("nickname")
        self.setStyleSheet("""
            QLabel, QPushButton, QLineEdit {
                font-family: Arial;
            }
            QLabel#input_label {
                font-size: 30px;
            }
            QLineEdit#input_name {
                font-size: 30px;
            }
            QPushButton#button {
                font-size: 30px;
            }
            QLabel#name_champ {
                font-size: 50px;
            }
            QLabel#nickname {
                font-size: 30px;
            }
        """)
        self.input_label.setAlignment(Qt.AlignCenter)
        self.name_champ.setAlignment(Qt.AlignCenter)
        self.nickname.setAlignment(Qt.AlignCenter)
        self.input_name.setAlignment(Qt.AlignCenter)
        self.button.clicked.connect(self.find)

    def find(self):
        try:
            response = requests.get(f"https://ddragon.leagueoflegends.com/cdn/15.16.1/data/en_US/champion/{self.input_name.text().capitalize()}.json", timeout=5)
            response.raise_for_status()
            data = response.json()
            if response.status_code == 200:
                self.display(data)
        except requests.exceptions.HTTPError as e:
            match response.status_code:
                case 404:
                    self.display_error("Champion not found")
                case 500:
                    self.display_error("Server error")
                case 403:
                    self.display_error("Please enter champion name")
                case _:
                    self.display_error(str(e))
        except requests.exceptions.ConnectionError:
            self.display_error("Connection error")
        except requests.exceptions.Timeout:
            self.display_error("Timeout error")
        except requests.exceptions.RequestException as e:
            self.display_error(str(e))
        except Exception as e:
            self.display_error(str(e))


    def display_error(self, message):
        self.name_champ.setText(message)
        self.name_champ.setStyleSheet("font-size: 30px;")
        self.nickname.clear()

    def display(self, data):
        self.name_champ.setText(data["data"][self.input_name.text().capitalize()]["title"])
        self.nickname.setText(self.format_text(data["data"][self.input_name.text().capitalize()]["lore"]))

    @staticmethod
    def format_text(text):
        a = list(text.split())
        string = ""
        for i in range(len(a)):
            if i % 9 == 0:
                string += "\n"
            string += a[i] + " "
        return string

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Lol()
    window.show()
    sys.exit(app.exec_())