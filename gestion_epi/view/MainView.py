'''!
@author: V. Verdon, R. F. Ndanteng Mbakeu
@version: 20261226
'''

from PyQt5.QtWidgets import QMainWindow, QWidget, QLabel, QPushButton, QStackedWidget,\
    QHBoxLayout, QVBoxLayout, QFrame
from PyQt5.QtGui import QIcon, QPixmap
from PyQt5.QtCore import Qt

from controller.MainCtrl import MainCtrl


class MainView(QMainWindow):
    '''!
    Fenêtre principale : menu latéral de navigation et zone centrale
    dans laquelle s'affichent les différentes vues de gestion
    '''

    ## Titre de la fenêtre
    TITRE_FENETRE = "Gestion EPI"
    ## Feuille de style de la fenêtre
    STYLE = """
        QFrame#sidebar { background: #0f2a44; }
        QLabel#appName { color: white; font-size: 22px; font-weight: bold; }
        QPushButton#navButton { background: transparent; color: #dbe4ee; border: none;
                                border-radius: 8px; padding: 14px 16px; text-align: left;
                                font-size: 15px; font-weight: bold; }
        QPushButton#navButton:hover { background: #17395c; }
        QPushButton#navButton:checked { background: #17395c; color: white; }
        QPushButton#navButton:disabled { color: #6f8399; }
        QPushButton#quitButton { background: transparent; color: #9fb1c4; border: 1px solid #2a4a6b;
                                 border-radius: 8px; padding: 10px; font-size: 13px; }
        QPushButton#quitButton:hover { background: #17395c; color: white; }
        QWidget#home { background: #f7f9fb; }
        QLabel#homeTitle { font-size: 26px; font-weight: bold; color: #0f2a44; }
        QLabel#homeText { font-size: 14px; color: #8a94a3; }
    """

    def __init__(self, ctrl:MainCtrl):
        '''!
        Constructeur
        @param ctrl contrôleur MainCtrl
        '''
        super().__init__()
        self.__ctrl = ctrl

        self.setWindowTitle(MainView.TITRE_FENETRE)
        self.setWindowIcon(QIcon("icons/epi.png"))
        self.resize(1400, 780)
        self.setStyleSheet(MainView.STYLE)

        central = QWidget()
        self.setCentralWidget(central)
        central_lay = QHBoxLayout(central)
        central_lay.setContentsMargins(0, 0, 0, 0)
        central_lay.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(250)
        side_lay = QVBoxLayout(sidebar)
        side_lay.setContentsMargins(16, 28, 16, 20)
        side_lay.setSpacing(6)

        logo = QLabel()
        logo.setPixmap(QPixmap("icons/epi.png").scaled(56, 56, Qt.KeepAspectRatio,
                                                         Qt.SmoothTransformation))
        app_name = QLabel("Gestion EPI")
        app_name.setObjectName("appName")
        side_lay.addWidget(logo, 0, Qt.AlignLeft)
        side_lay.addWidget(app_name)
        side_lay.addSpacing(40)

        self.__butMaterial = self.__navButton("Matériels / Fiches de vie")
        self.__butSearch = self.__navButton("Recherche de matériel")
        self.__butManufacturer = self.__navButton("Fabricants")
        self.__butControl = self.__navButton("Contrôles périodiques")
        for button in (self.__butMaterial, self.__butSearch):
            button.setEnabled(False)
            button.setToolTip("Module en cours de développement")
        for button in (self.__butMaterial, self.__butSearch, self.__butManufacturer, self.__butControl):
            side_lay.addWidget(button)
        side_lay.addStretch()

        self.__butQuit = QPushButton("Quitter")
        self.__butQuit.setObjectName("quitButton")
        self.__butQuit.setCursor(Qt.PointingHandCursor)
        side_lay.addWidget(self.__butQuit)
        central_lay.addWidget(sidebar)

        self.__stack = QStackedWidget()
        self.__home = self.__homePage()
        self.__stack.addWidget(self.__home)
        central_lay.addWidget(self.__stack)

        self.__butManufacturer.clicked.connect(self.showManufacturers)
        self.__butControl.clicked.connect(self.showControls)
        self.__butQuit.clicked.connect(self.__ctrl.quit)

        self.show()

    def __navButton(self, text:str) -> QPushButton:
        '''!
        Crée un bouton du menu latéral
        @param text libellé du bouton
        @return QPushButton
        '''
        button = QPushButton(text)
        button.setObjectName("navButton")
        button.setCheckable(True)
        button.setAutoExclusive(True)
        button.setCursor(Qt.PointingHandCursor)
        return button

    def __homePage(self) -> QWidget:
        '''!
        Crée la page d'accueil affichée au lancement
        @return QWidget
        '''
        home = QWidget()
        home.setObjectName("home")
        lay = QVBoxLayout(home)
        lay.setContentsMargins(40, 32, 40, 32)
        title = QLabel("Bienvenue")
        title.setObjectName("homeTitle")
        text = QLabel("Choisissez une rubrique dans le menu de gauche pour gérer\n"
                      "les équipements de protection individuelle du club.")
        text.setObjectName("homeText")
        lay.addWidget(title)
        lay.addWidget(text)
        lay.addStretch()
        return home

    def setContent(self, view:QWidget):
        '''!
        Affiche une vue dans la zone centrale, à la place de la vue précédente
        @param view vue à afficher
        '''
        current = self.__stack.currentWidget()
        self.__stack.addWidget(view)
        self.__stack.setCurrentWidget(view)
        if current is not self.__home:
            self.__stack.removeWidget(current)
            current.deleteLater()

    def showManufacturers(self):
        '''!
        Affiche la gestion des fabricants dans la zone centrale
        @see controller.MainCtrl.manufacturerUI
        '''
        self.setContent(self.__ctrl.manufacturerUI())

    def showControls(self):
        '''!
        Affiche la gestion des contrôles périodiques dans la zone centrale
        @see controller.MainCtrl.controlUI
        '''
        self.setContent(self.__ctrl.controlUI())

    def closeEvent(self, event):
        '''!
        Gestion événement si l'on ferme la fenêtre en cliquant sur la croix
        '''
        self.__ctrl.quit()