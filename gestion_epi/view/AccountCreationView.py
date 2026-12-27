'''!
@file AccountCreationView.py
@brief Vue d'inscription.
'''

import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPainter, QPixmap
from PyQt5.QtWidgets import (QApplication, QFrame, QGraphicsDropShadowEffect,
                             QHBoxLayout, QLabel, QLineEdit, QPushButton,
                             QVBoxLayout, QWidget)
from controller.AccountCreationCtrl import AccountCreationController


class CreationPage(QWidget):
    '''!
    @brief Page d'inscription.
    '''
    def __init__(self):
        '''!
        @brief Construit la page.
        '''
        super().__init__()
        self.setWindowTitle("Créer un compte")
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

        title = QLabel("Créer un compte")
        title.setObjectName("titre")
        title.setAlignment(Qt.AlignCenter)
        lay.addWidget(title)
        lay.addSpacing(16)

        self.firstNameInput = self.addField(lay, "Prénom", "Votre prénom")
        self.lastNameInput = self.addField(lay, "Nom", "Votre nom")
        self.loginInput = self.addField(lay, "Identifiant", "Choisissez un identifiant")
        self.passwordInput = self.addField(lay, "Mot de passe", "Choisissez un mot de passe")
        lay.addSpacing(10)

        self.createBtn = QPushButton("Créer mon compte")
        self.createBtn.setObjectName("createBtn")
        self.createBtn.setCursor(Qt.PointingHandCursor)
        lay.addWidget(self.createBtn)
        lay.addSpacing(14)

        self.backBtn = QPushButton("Retour à la connexion")
        self.backBtn.setObjectName("backBtn")
        self.backBtn.setCursor(Qt.PointingHandCursor)
        lay.addWidget(self.backBtn, alignment=Qt.AlignCenter)

        root.addWidget(card, 1, Qt.AlignCenter)

        self.setStyleSheet("""
            QFrame#card { background: white; border-radius: 18px; }
            QLabel#titre { font-size: 32px; font-weight: bold; color: #0F2F5E; }
            QLabel#label { font-size: 14px; font-weight: bold; color: #0F2F5E; }
            QLineEdit { border: 1px solid #D5DBE5; border-radius: 8px; padding: 12px 10px; font-size: 15px; }
            QLineEdit:focus { border: 1px solid #0F2F5E; }
            QPushButton#createBtn { background: #0F2F5E; color: white; border: none;
                                    border-radius: 8px; padding: 15px; font-size: 16px; font-weight: bold; }
            QPushButton#createBtn:hover { background: #16407F; }
            QPushButton#backBtn { background: transparent; border: none; color: #0F2F5E;
                                  font-size: 15px; text-decoration: underline; }
        """)
        self.ctrl = AccountCreationController(self)

    def addField(self, lay, text, placeholder):
        '''!
        @brief Ajoute un champ avec son libellé.
        @param lay Mise en page.
        @param text Libellé.
        @param placeholder Texte indicatif.
        @return Zone de saisie.
        '''
        label = QLabel(text)
        label.setObjectName("label")
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        lay.addWidget(label)
        lay.addWidget(field)
        lay.addSpacing(8)
        return field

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
    page = CreationPage()
    page.show()
    sys.exit(app.exec_())
