from PyQt6.QtWidgets import QWidget, QGridLayout, QPushButton, QLineEdit
from model import Calculator


class CalculatorWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.calculator = Calculator()

        self.setWindowTitle("Calculator")

        layout = QGridLayout()

        self.input = QLineEdit()
        layout.addWidget(self.input, 0, 0, 1, 4)

        buttons = [
            ('7',1,0),('8',1,1),('9',1,2),('/',1,3),
            ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
            ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
            ('0',4,0),('.',4,1),('=',4,2),('+',4,3),
            ('C',5,0)
        ]

        for text,row,col in buttons:
            button = QPushButton(text)
            button.clicked.connect(lambda checked, t=text: self.on_button_click(t))
            layout.addWidget(button,row,col)

        self.setLayout(layout)

    def on_button_click(self, char):

        if char == "=":
            result = self.calculator.calculate()
            self.input.setText(str(result))

        elif char == "C":
            self.calculator.clear_expression()
            self.input.clear()

        else:
            self.calculator.add_to_expression(char)
            self.input.setText(self.calculator.get_expression())