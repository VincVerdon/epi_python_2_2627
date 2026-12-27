'''!
@file AccountManagementView.py
@brief Vue de gestion des comptes.
'''

import sys

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPainter, QPixmap
from PyQt5.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
                             QLabel, QPushButton, QTableWidget,
                             QTableWidgetItem, QVBoxLayout, QWidget)

from view.AccountCreationView import CreationPage


class AccountManagementPage(QWidget):
    '''!
    @brief Page de gestion des comptes.
    '''
    deleteRequested = pyqtSignal(int)

    def __init__(self):
        '''!
        @brief Construit la page.
        '''
        super().__init__()
        self.setWindowTitle("Gestion des comptes")
        self.resize(1280, 720)
        self.bg = QPixmap("/var/www/html/dev/epi_python_2_2627/rendu_graphique/Rendu fond.png")

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        menu = QFrame()
        menu.setObjectName("menu")
        menu.setFixedWidth(240)
        menu_layout = QVBoxLayout(menu)
        menu_layout.setContentsMargins(12, 30, 12, 12)
        menu_title = QLabel("Gestion EPI")
        menu_title.setObjectName("titreMenu")
        menu_layout.addWidget(menu_title)
        menu_layout.addSpacing(40)
        for text in ("Matériels /\nFiches de vie", "Contrôles\npériodiques",
                      "Recherche de\nmatériel", "Fabricants", "Gestion des\ncomptes"):
            btn = QPushButton(text)
            btn.setObjectName("navActif" if text.startswith("Gestion") else "nav")
            menu_layout.addWidget(btn)
        menu_layout.addStretch(1)
        root.addWidget(menu)

        content = QVBoxLayout()
        content.setContentsMargins(40, 40, 40, 40)
        header = QHBoxLayout()
        title = QLabel("Gestion des comptes")
        title.setObjectName("titre")
        self.createBtn = QPushButton("Créer un compte")
        self.createBtn.setObjectName("createBtn")
        header.addWidget(title)
        header.addStretch(1)
        header.addWidget(self.createBtn)
        content.addLayout(header)
        content.addSpacing(30)

        card = QFrame()
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Prénom", "Nom", "Identifiant", "Rôle", "Actions"])
        self.table.verticalHeader().hide()
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.table.setShowGrid(False)
        self.table.setSelectionMode(QTableWidget.NoSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        card_layout.addWidget(self.table)

        footer = QHBoxLayout()
        footer.setContentsMargins(22, 14, 22, 14)
        footer.addStretch(1)
        for text in ("<", "1", ">"):
            page = QPushButton(text)
            page.setObjectName("pageActive" if text == "1" else "page")
            page.setFixedSize(34, 34)
            footer.addWidget(page)
        card_layout.addLayout(footer)
        content.addWidget(card)
        content.addStretch(1)
        root.addLayout(content, 1)

        self.creation = CreationPage()
        self.createBtn.clicked.connect(self.openCreation)
        self.creation.backBtn.clicked.connect(self.goBack)

        self.setStyleSheet("""
            QFrame#menu { background: #0B2A55; }
            QLabel#titreMenu { color: white; font-size: 28px; font-weight: bold; padding-left: 14px; }
            QPushButton#nav, QPushButton#navActif { color: white; text-align: left; border: none;
                                                    border-radius: 8px; padding: 14px 16px; font-size: 15px; }
            QPushButton#nav { background: transparent; }
            QPushButton#navActif { background: #1D4A82; }
            QLabel#titre { font-size: 38px; font-weight: bold; color: #0F2F5E; }
            QPushButton#createBtn { background: #0F2F5E; color: white; border: none;
                                    border-radius: 8px; padding: 16px 24px; font-size: 16px; font-weight: bold; }
            QFrame#card { background: white; border: 1px solid #E5E9F0; border-radius: 12px; }
            QTableWidget { background: white; border: none; font-size: 15px; color: #1E2A3C; }
            QTableWidget::item { border-bottom: 1px solid #EEF1F6; padding-left: 10px; }
            QHeaderView::section { background: white; color: #0F2F5E; font-size: 15px; font-weight: bold;
                                   border: none; border-bottom: 1px solid #E5E9F0; padding: 16px 10px; }
            QLabel#badgeAdmin, QLabel#badgeUser { border-radius: 14px; padding: 5px 14px;
                                                  font-size: 13px; font-weight: bold; }
            QLabel#badgeAdmin { background: #DCE8FF; color: #1D4ED8; }
            QLabel#badgeUser { background: #EEF1F6; color: #3B4658; }
            QPushButton#supprimer { background: white; border: 1px solid #D5DBE5; border-radius: 8px; font-size: 16px; }
            QPushButton#page, QPushButton#pageActive { border: 1px solid #D5DBE5; border-radius: 6px;
                                                       background: white; color: #5B6678; font-weight: bold; }
            QPushButton#pageActive { background: #0F2F5E; color: white; border: none; }
        """)

    def openCreation(self):
        '''!
        @brief Ouvre la page d'inscription.
        '''
        self.creation.setGeometry(self.geometry())
        self.hide()
        self.creation.show()

    def goBack(self):
        '''!
        @brief Revient à la liste.
        '''
        self.setGeometry(self.creation.geometry())
        self.creation.hide()
        self.show()

    def buildCell(self, widget):
        '''!
        @brief Place un widget dans une cellule.
        @param widget Widget.
        @return Cellule.
        '''
        cell = QWidget()
        lay = QHBoxLayout(cell)
        lay.setContentsMargins(10, 0, 10, 0)
        lay.addWidget(widget)
        lay.addStretch(1)
        return cell

    def showAccounts(self, accounts):
        '''!
        @brief Remplit le tableau.
        @param accounts Tuples (id, prénom, nom, identifiant, rôle).
        '''
        self.table.setRowCount(len(accounts))
        self.table.setFixedHeight(62 + 56 * len(accounts))
        for row, (account_id, first_name, last_name, login, role) in enumerate(accounts):
            for col, text in enumerate((first_name, last_name, login)):
                self.table.setItem(row, col, QTableWidgetItem(text))
            badge = QLabel(role)
            badge.setObjectName("badgeAdmin" if role == "Administrateur" else "badgeUser")
            badge.setFixedHeight(28)
            self.table.setCellWidget(row, 3, self.buildCell(badge))
            delete_btn = QPushButton("🗑")
            delete_btn.setObjectName("supprimer")
            delete_btn.setFixedSize(36, 36)
            delete_btn.clicked.connect(lambda _, i=account_id: self.deleteRequested.emit(i))
            self.table.setCellWidget(row, 4, self.buildCell(delete_btn))
            self.table.setRowHeight(row, 56)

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
    page = AccountManagementPage()
    page.show()
    sys.exit(app.exec_())
