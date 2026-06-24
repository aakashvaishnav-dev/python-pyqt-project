import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
)

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("PyQt Practice")
window.resize(400, 250)

label = QLabel("Hello Aakash", window)
label.move(140, 50)

button = QPushButton("Click me", window)
button.move(140, 120)


def clicked():
    label.setText("Button clicked ✅")
    label.adjustSize()


button.clicked.connect(clicked)

window.show()

sys.exit(app.exec())