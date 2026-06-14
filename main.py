import sys
from PyQt6.QtWidgets import QApplication
from ui import GameVaultUI

app = QApplication(sys.argv)

window = GameVaultUI()
window.show()

sys.exit(app.exec())