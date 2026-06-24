import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
)


class Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator")
        self.resize(300, 250)

        # input boxes
        self.num1 = QLineEdit()
        self.num1.setPlaceholderText("Enter first number")

        self.num2 = QLineEdit()
        self.num2.setPlaceholderText("Enter second number")

        # result label
        self.result = QLabel("Result = ")

        # buttons
        add_btn = QPushButton("Add")
        sub_btn = QPushButton("Subtract")
        mul_btn = QPushButton("Multiply")
        div_btn = QPushButton("Divide")

        # connect buttons
        add_btn.clicked.connect(self.add)
        sub_btn.clicked.connect(self.subtract)
        mul_btn.clicked.connect(self.multiply)
        div_btn.clicked.connect(self.divide)

        # layout
        layout = QVBoxLayout()

        layout.addWidget(self.num1)
        layout.addWidget(self.num2)

        layout.addWidget(add_btn)
        layout.addWidget(sub_btn)
        layout.addWidget(mul_btn)
        layout.addWidget(div_btn)

        layout.addWidget(self.result)

        self.setLayout(layout)

    def add(self):
        a = float(self.num1.text())
        b = float(self.num2.text())
        self.result.setText(f"Result = {a + b}")

    def subtract(self):
        a = float(self.num1.text())
        b = float(self.num2.text())
        self.result.setText(f"Result = {a - b}")

    def multiply(self):
        a = float(self.num1.text())
        b = float(self.num2.text())
        self.result.setText(f"Result = {a * b}")

    def divide(self):
        a = float(self.num1.text())
        b = float(self.num2.text())

        if b == 0:
            self.result.setText("Cannot divide by zero")
        else:
            self.result.setText(f"Result = {a / b}")


app = QApplication(sys.argv)

window = Calculator()
window.show()

sys.exit(app.exec())
