import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
)

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Name App")
window.resize(400, 250)

box = QLineEdit(window)
box.move(120, 50)
box.resize(150, 30)

label = QLabel("", window)
label.move(120, 150)

button = QPushButton("Show", window)
button.move(150, 100)


def show_name():
    name = box.text()
    label.setText(f"Hello {name}")
    label.adjustSize()


button.clicked.connect(show_name)

window.show()
sys.exit(app.exec())