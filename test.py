from PySide6.QtWidgets import QApplication, QLabel
import sys

app = QApplication(sys.argv)

label = QLabel("Hello! Supply & Demand Replay")
label.resize(400, 100)
label.show()

sys.exit(app.exec())
