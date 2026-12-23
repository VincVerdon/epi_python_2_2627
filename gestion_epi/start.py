import sys
from PyQt5.QtWidgets import QApplication

from controller.AccountConnextionCtrl import AccountConnectionController
from view.AccountConnectionView import LoginPage

if __name__ == '__main__':
    app = QApplication(sys.argv)
    page = LoginPage()
    ctrl = AccountConnectionController(page)
    page.show()
    sys.exit(app.exec())