import sys
from PyQt6.QtWidgets import QApplication
from controller import CalculatorWindow

app = QApplication(sys.argv)

window = CalculatorWindow()
window.show()

sys.exit(app.exec())