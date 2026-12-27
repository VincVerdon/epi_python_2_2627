'''!
@file AccountConnectionView.py
@brief Vue de connexion.
'''

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from controller.AccountConnextionCtrl import AccountConnectionController
from view.AccountCreationView import CreationPage
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPainter, QPixmap
from PyQt5.QtWidgets import (QApplication, QFrame, QGraphicsDropShadowEffect,
                             QHBoxLayout, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QWidget)


class LoginPage(QWidget):
    '''!
    @brief Page de connexion.
    '''
    def __init__(self):
        '''!
        @brief Construit la page.
        '''
        super().__init__()
        self.setWindowTitle("Connexion")
        self.resize(1280, 720)
        self.bg = QPixmap("/var/www/html/dev/epi_python_2_2627/rendu_graphique/Rendu fond.png")

        root = QHBoxLayout(self)
        root.setContentsMargins(40, 40, 40, 40)
        root.addStretch(1)

        card = QFrame()
        card.setObjectName("card")
        card.setFixedWidth(470)
        shadow = QGraphicsDropShadowEffect(card)
        shadow.setBlurRadius(40)
        shadow.setOffset(0, 8)
        shadow.setColor(QColor(15, 47, 94, 45))
        card.setGraphicsEffect(shadow)

        lay = QVBoxLayout(card)
        lay.setContentsMargins(38, 36, 38, 32)

        title = QLabel("Connexion")
        title.setObjectName("titre")
        title.setAlignment(Qt.AlignCenter)
        lay.addWidget(title)
        lay.addSpacing(20)

        self.loginInput = QLineEdit()
        self.loginInput.setPlaceholderText("Identifiant")
        lay.addWidget(self.loginInput)
        lay.addSpacing(14)

        self.passwordInput = QLineEdit()
        self.passwordInput.setPlaceholderText("Mot de passe")
        lay.addWidget(self.passwordInput)
        lay.addSpacing(22)

        self.loginBtn = QPushButton("Se connecter")
        self.loginBtn.setObjectName("loginBtn")
        self.loginBtn.setCursor(Qt.PointingHandCursor)
        lay.addWidget(self.loginBtn)
        lay.addSpacing(18)

        self.registerBtn = QPushButton("Créer un compte")
        self.registerBtn.setObjectName("registerBtn")
        self.registerBtn.setCursor(Qt.PointingHandCursor)
        lay.addWidget(self.registerBtn, alignment=Qt.AlignCenter)

        root.addWidget(card, 1, Qt.AlignCenter)

        self.setStyleSheet("""
            QFrame#card { background: white; border-radius: 18px; }
            QLabel#titre { font-size: 32px; font-weight: bold; color: #0F2F5E; }
            QLineEdit { border: 1px solid #D5DBE5; border-radius: 8px; padding: 14px 10px; font-size: 15px; }
            QLineEdit:focus { border: 1px solid #0F2F5E; }
            QPushButton#loginBtn { background: #0F2F5E; color: white; border: none;
                                   border-radius: 8px; padding: 15px; font-size: 16px; font-weight: bold; }
            QPushButton#loginBtn:hover { background: #16407F; }
            QPushButton#registerBtn { background: transparent; border: none; color: #0F2F5E;
                                      font-size: 15px; font-weight: bold; text-decoration: underline; }
        """)

    def paintEvent(self, event):
        '''!
        @brief Dessine l'image de fond.
        @param event Événement Qt.
        '''
        img = self.bg.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        QPainter(self).drawPixmap((self.width() - img.width()) // 2,
                                  (self.height() - img.height()) // 2, img)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    page = LoginPage()
    controller = AccountConnectionController(page)
    page.show()
    sys.exit(app.exec_())
