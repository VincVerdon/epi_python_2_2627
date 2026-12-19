'''!
Thème graphique commun à toutes les fenêtres de l'application de bureau
Reprend la charte des maquettes (bleu marine, fond clair, boutons arrondis)
@author: Samson HOUNDEGLA
@version: 20261218
'''

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QMainWindow

#Couleurs de la charte
NAVY = "#0e2c4d"
NAVY_DARK = "#0f2f4f"
BLUE = "#1f5f95"
TEXT = "#1f3347"
TITLE = "#12395c"
MUTED = "#8a97a8"
BACKGROUND = "#f6f8fb"
BORDER = "#e3e8ef"

APP_NAME = "Gestion EPI"
FOOTER_TEXT = "Gestion EPI  -  SAE502  -  Fédération française de spéléologie"

STYLESHEET = """
QWidget { font-family: "Segoe UI", "DejaVu Sans", Arial, sans-serif; font-size: 10pt; color: %(TEXT)s; }
QMainWindow, QDialog { background: %(BACKGROUND)s; }
QWidget#pageBody, QWidget#editForm { background: %(BACKGROUND)s; }

/* En-tête commun : bandeau marine avec le nom de l'application */
QFrame#brandBar { background: %(NAVY)s; }
QLabel#brandTitle { color: white; font-size: 13pt; font-weight: bold; background: transparent; }
QLabel#brandSubtitle { color: #c9d6e4; background: transparent; }
QLabel#pageTitle { color: %(TITLE)s; font-size: 20pt; font-weight: bold; background: transparent; }
QLabel#pageSubtitle { color: %(MUTED)s; background: transparent; }

/* Menus */
QMenuBar { background: %(NAVY)s; color: white; }
QMenuBar::item { padding: 6px 12px; background: transparent; color: white; }
QMenuBar::item:selected { background: %(BLUE)s; }
QMenu { background: white; border: 1px solid %(BORDER)s; }
QMenu::item { padding: 6px 28px 6px 12px; }
QMenu::item:selected { background: #e8f0f8; color: %(TITLE)s; }

/* Barre d'outils */
QToolBar { background: white; border: none; border-bottom: 1px solid %(BORDER)s; spacing: 6px; padding: 4px; }
QToolButton { background: transparent; border: 1px solid transparent; border-radius: 6px; padding: 4px 8px; }
QToolButton:hover { background: #e8f0f8; border-color: #d5e1ee; }

/* Tableaux */
QTableWidget { background: white; border: 1px solid %(BORDER)s; gridline-color: transparent;
    selection-background-color: #e1ecf7; selection-color: %(TITLE)s; }
QTableWidget::item { padding: 6px; border-bottom: 1px solid #eef1f5; }
QHeaderView::section { background: white; color: %(TITLE)s; font-weight: bold; border: none;
    border-bottom: 1px solid %(BORDER)s; padding: 8px; }

/* Boutons et champs de saisie */
QPushButton { background: white; border: 1px solid #cfd8e3; border-radius: 6px; padding: 6px 18px; }
QPushButton:hover { background: #eef3f9; }
QPushButton[primary="true"] { background: %(NAVY_DARK)s; color: white; border: none; font-weight: bold; }
QPushButton[primary="true"]:hover { background: %(BLUE)s; }
QLineEdit { background: white; border: 1px solid #d5dde8; border-radius: 6px; padding: 6px 8px; }
QLineEdit:focus { border-color: %(BLUE)s; }
QLineEdit:read-only { background: #eef1f5; color: #6b7a8c; }

/* Pied de page commun : barre d'état marine */
QStatusBar { background: %(NAVY)s; }
QStatusBar QLabel { color: #c9d6e4; background: transparent; padding: 2px 8px; }
""" % dict(NAVY=NAVY, NAVY_DARK=NAVY_DARK, BLUE=BLUE, TEXT=TEXT, TITLE=TITLE,
           MUTED=MUTED, BACKGROUND=BACKGROUND, BORDER=BORDER)


def applyTheme(app):
    '''!
    Applique le thème à toute l'application
    A appeler une fois dans start.py, juste après la création de QApplication
    @param app: instance de QApplication
    '''
    app.setStyleSheet(STYLESHEET)


def buildPage(title:str, subtitle:str, content:QWidget) -> QWidget:
    '''!
    Construit le corps commun d'une fenêtre : bandeau d'en-tête, titre, sous-titre, contenu
    @param title: titre de la page (ex : "Fabricants")
    @param subtitle: phrase d'explication sous le titre
    @param content: widget central de la page (tableau, formulaire...)
    @return: widget à passer à setCentralWidget
    '''
    page = QWidget()
    page.setObjectName("pageBody")
    layout = QVBoxLayout(page)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    
    #En-tête commun
    bar = QFrame()
    bar.setObjectName("brandBar")
    barLayout = QHBoxLayout(bar)
    barLayout.setContentsMargins(24, 10, 24, 10)
    brand = QLabel(APP_NAME)
    brand.setObjectName("brandTitle")
    barLayout.addWidget(brand)
    barLayout.addStretch(1)
    layout.addWidget(bar)
    
    #Titre de la page et contenu
    body = QVBoxLayout()
    body.setContentsMargins(24, 20, 24, 16)
    body.setSpacing(6)
    lTitle = QLabel(title)
    lTitle.setObjectName("pageTitle")
    lSub = QLabel(subtitle)
    lSub.setObjectName("pageSubtitle")
    lSub.setWordWrap(True)
    body.addWidget(lTitle)
    body.addWidget(lSub)
    body.addSpacing(10)
    body.addWidget(content, 1)
    layout.addLayout(body, 1)
    return page


def addFooter(window:QMainWindow):
    '''!
    Ajoute le pied de page commun (barre d'état) à une fenêtre principale
    @param window: QMainWindow à compléter
    '''
    window.statusBar().addWidget(QLabel(FOOTER_TEXT))
