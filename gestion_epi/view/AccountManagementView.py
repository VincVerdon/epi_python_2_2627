import sys

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPainter, QPixmap
from PyQt5.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
                             QLabel, QPushButton, QTableWidget,
                             QTableWidgetItem, QVBoxLayout, QWidget)

from view.AccountCreationView import CreationPage
from controller.AccountManagementCtrl import AccountManagementController


class GestionComptesPage(QWidget):
    suppression_demandee = pyqtSignal(int)

    def __init__(self):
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
        menu_lay = QVBoxLayout(menu)
        menu_lay.setContentsMargins(12, 30, 12, 12)
        titre_menu = QLabel("Gestion EPI")
        titre_menu.setObjectName("titreMenu")
        menu_lay.addWidget(titre_menu)
        menu_lay.addSpacing(40)
        for texte in ("Matériels /\nFiches de vie", "Contrôles\npériodiques",
                      "Recherche de\nmatériel", "Fabricants", "Gestion des\ncomptes"):
            btn = QPushButton(texte)
            btn.setObjectName("navActif" if texte.startswith("Gestion") else "nav")
            menu_lay.addWidget(btn)
        menu_lay.addStretch(1)
        root.addWidget(menu)

        contenu = QVBoxLayout()
        contenu.setContentsMargins(40, 40, 40, 40)
        haut = QHBoxLayout()
        titre = QLabel("Gestion des comptes")
        titre.setObjectName("titre")
        self.create_btn = QPushButton("Créer un compte")
        self.create_btn.setObjectName("createBtn")
        haut.addWidget(titre)
        haut.addStretch(1)
        haut.addWidget(self.create_btn)
        contenu.addLayout(haut)
        contenu.addSpacing(30)

        card = QFrame()
        card.setObjectName("card")
        card_lay = QVBoxLayout(card)
        card_lay.setContentsMargins(0, 0, 0, 0)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Prénom", "Nom", "Identifiant", "Rôle", "Actions"])
        self.table.verticalHeader().hide()
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.table.setShowGrid(False)
        self.table.setSelectionMode(QTableWidget.NoSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        card_lay.addWidget(self.table)

        bas = QHBoxLayout()
        bas.setContentsMargins(22, 14, 22, 14)
        bas.addStretch(1)
        for texte in ("<", "1", ">"):
            page = QPushButton(texte)
            page.setObjectName("pageActive" if texte == "1" else "page")
            page.setFixedSize(34, 34)
            bas.addWidget(page)
        card_lay.addLayout(bas)
        contenu.addWidget(card)
        contenu.addStretch(1)
        root.addLayout(contenu, 1)

        # page de création de compte
        self.creation = CreationPage()
        self.create_btn.clicked.connect(self.ouvrir_creation)
        self.creation.back_btn.clicked.connect(self.retour)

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
        self.ctrl = AccountManagementController(self)

    def ouvrir_creation(self):
        self.creation.setGeometry(self.geometry())
        self.hide()
        self.creation.show()

    def retour(self):
        self.setGeometry(self.creation.geometry())
        self.creation.hide()
        self.show()

    def cellule(self, widget):
        cell = QWidget()
        lay = QHBoxLayout(cell)
        lay.setContentsMargins(10, 0, 10, 0)
        lay.addWidget(widget)
        lay.addStretch(1)
        return cell

    def afficher_comptes(self, comptes):
        # comptes : liste de tuples (id, prenom, nom, identifiant, role)
        self.table.setRowCount(len(comptes))
        self.table.setFixedHeight(62 + 56 * len(comptes))
        for ligne, (id_compte, prenom, nom, login, role) in enumerate(comptes):
            for col, texte in enumerate((prenom, nom, login)):
                self.table.setItem(ligne, col, QTableWidgetItem(texte))
            badge = QLabel(role)
            badge.setObjectName("badgeAdmin" if role == "Administrateur" else "badgeUser")
            badge.setFixedHeight(28)
            self.table.setCellWidget(ligne, 3, self.cellule(badge))
            supprimer = QPushButton("🗑")
            supprimer.setObjectName("supprimer")
            supprimer.setFixedSize(36, 36)
            supprimer.clicked.connect(lambda _, i=id_compte: self.suppression_demandee.emit(i))
            self.table.setCellWidget(ligne, 4, self.cellule(supprimer))
            self.table.setRowHeight(ligne, 56)

    def paintEvent(self, event):
        img = self.bg.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        QPainter(self).drawPixmap((self.width() - img.width()) // 2,
                                  (self.height() - img.height()) // 2, img)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    page = GestionComptesPage()
    page.show()
    sys.exit(app.exec_())