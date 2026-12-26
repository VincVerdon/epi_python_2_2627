'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261226
'''

from datetime import date, timedelta
from PyQt5.QtWidgets import QMainWindow, QWidget, QFrame, QLabel, QPushButton, QToolButton,\
    QComboBox, QMenu, QTableWidget, QTableWidgetItem, QAbstractItemView, QHeaderView,\
    QHBoxLayout, QVBoxLayout, QMessageBox
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap, QPainter, QPen, QBrush
from PyQt5.QtCore import Qt, QSize
from model.Control import Control
from controller.ControlCtrl import ControlCtrl


class ControlView(QMainWindow):
    '''!
    Vue affichant la liste des contrôles périodiques :
    filtres, tableau paginé et actions sur chaque contrôle
    @note Affichée dans la zone centrale de la fenêtre principale (MainView.setContent)
    '''

    ## Couleur principale de l'interface
    MAIN_COLOR = "#0f2a44"
    ## Nombre de lignes par page proposés
    PAGE_SIZES = [5, 10, 20]
    ## Style de badge pour chaque statut : (fond, texte, symbole)
    STATUS_STYLES = {
        Control.STATUS_OK: ("#e6f6ea", "#2e7d4f", "✓"),
        Control.STATUS_SOON: ("#fdf0dc", "#c77c12", "◷"),
        Control.STATUS_LATE: ("#fde4e4", "#c62828", "!")
    }
    ## Périodes proposées dans le filtre : (libellé, code)
    PERIODS = [("Toutes les périodes", None), ("12 derniers mois", "last12"),
               ("Année en cours", "thisYear"), ("Année précédente", "lastYear")]
    ## Feuille de style de la fenêtre
    STYLE = """
        #page { background: #f7f9fb; }
        QLabel#title { font-size: 26px; font-weight: bold; color: #0f2a44; }
        QLabel#subtitle { font-size: 13px; color: #8a94a3; }
        QPushButton#addButton { background: #0f2a44; color: white; border: none; border-radius: 6px;
                                padding: 10px 18px; font-size: 14px; font-weight: bold; }
        QPushButton#addButton:hover { background: #1b3d5f; }
        QComboBox { background: white; border: 1px solid #e3e7ec; border-radius: 6px;
                    padding: 8px 12px; min-width: 200px; color: #33475b; }
        QFrame#card { background: white; border: 1px solid #e3e7ec; border-radius: 8px; }
        QComboBox::drop-down { border: none; width: 24px; }
        QTableWidget { border: none; background: white; outline: 0; color: #33475b;
                       selection-background-color: #eef3f8; selection-color: #0f2a44; }
        QTableWidget::item { border-bottom: 1px solid #f0f2f5; padding-left: 8px; }
        QHeaderView::section { background: white; border: none; border-bottom: 1px solid #e3e7ec;
                               padding: 10px 8px; font-weight: bold; color: #33475b; }
        QToolButton { border: none; padding: 4px; font-size: 18px; color: #33475b; }
        QToolButton:hover { background: #eef3f8; border-radius: 4px; }
        QToolButton::menu-indicator { image: none; }
        QPushButton#pageButton { background: white; border: 1px solid #e3e7ec; border-radius: 4px;
                                 min-width: 32px; min-height: 32px; color: #33475b; }
        QPushButton#pageButton:disabled { color: #c5ccd5; }
        QLabel#pageLabel { background: #0f2a44; color: white; border-radius: 4px;
                           min-width: 32px; min-height: 32px; font-weight: bold; }
        QLabel#countLabel { color: #33475b; font-weight: bold; }
    """

    def __init__(self, ctrl:ControlCtrl, controls_list:list):
        '''!
        Constructeur
        @param ctrl contrôleur ControlCtrl
        @param controls_list liste des contrôles à afficher
        '''
        super().__init__()
        self.__ctrl = ctrl
        self.__controls = []
        self.__rowControls = []
        self.__page = 0

        self.setWindowTitle("Contrôles périodiques")
        self.setWindowIcon(QIcon("icons/epi.png"))
        self.resize(1150, 700)
        self.setStyleSheet(ControlView.STYLE)

        page = QWidget()
        page.setObjectName("page")
        self.setCentralWidget(page)
        page_lay = QVBoxLayout(page)
        page_lay.setContentsMargins(32, 24, 32, 24)
        page_lay.setSpacing(20)

        header_lay = QHBoxLayout()
        title_lay = QVBoxLayout()
        title = QLabel("Contrôles périodiques")
        title.setObjectName("title")
        subtitle = QLabel("Suivez et gérez les contrôles périodiques de vos équipements pour\n"
                          "garantir leur conformité et la sécurité des utilisateurs.")
        subtitle.setObjectName("subtitle")
        title_lay.addWidget(title)
        title_lay.addWidget(subtitle)
        self.__butAdd = QPushButton("⊕  Ajouter un contrôle")
        self.__butAdd.setObjectName("addButton")
        self.__butAdd.setCursor(Qt.PointingHandCursor)
        header_lay.addLayout(title_lay)
        header_lay.addStretch()
        header_lay.addWidget(self.__butAdd, 0, Qt.AlignTop)
        page_lay.addLayout(header_lay)

        filter_lay = QHBoxLayout()
        self.__cbMaterial = QComboBox()
        self.__cbStatus = QComboBox()
        self.__cbStatus.addItem("Tous les statuts", None)
        for status in ControlView.STATUS_STYLES:
            self.__cbStatus.addItem(status, status)
        self.__cbPeriod = QComboBox()
        for label, code in ControlView.PERIODS:
            self.__cbPeriod.addItem(label, code)
        filter_lay.addWidget(self.__cbMaterial)
        filter_lay.addWidget(self.__cbStatus)
        filter_lay.addWidget(self.__cbPeriod)
        filter_lay.addStretch()
        page_lay.addLayout(filter_lay)

        card = QFrame()
        card.setObjectName("card")
        card_lay = QVBoxLayout(card)
        card_lay.setContentsMargins(16, 8, 16, 12)
        page_lay.addWidget(card)

        self.__grid = QTableWidget()
        self.__grid.setColumnCount(6)
        self.__grid.setHorizontalHeaderLabels(["Matériel", "Date du contrôle", "Contrôleur",
                                               "Résultat", "Prochain contrôle", "Actions"])
        self.__grid.verticalHeader().setVisible(False)
        self.__grid.verticalHeader().setDefaultSectionSize(60)
        self.__grid.setShowGrid(False)
        self.__grid.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.__grid.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.__grid.setSelectionMode(QAbstractItemView.SingleSelection)
        self.__grid.setFocusPolicy(Qt.NoFocus)
        header = self.__grid.horizontalHeader()
        header.setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header.setHighlightSections(False)
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        for col, width in ((1, 175), (2, 170), (3, 150), (4, 175), (5, 100)):
            header.setSectionResizeMode(col, QHeaderView.Fixed)
            self.__grid.setColumnWidth(col, width)
        card_lay.addWidget(self.__grid)

        footer_lay = QHBoxLayout()
        self.__lCount = QLabel()
        self.__lCount.setObjectName("countLabel")
        self.__butPrev = QPushButton("‹")
        self.__butPrev.setObjectName("pageButton")
        self.__lPage = QLabel()
        self.__lPage.setObjectName("pageLabel")
        self.__lPage.setAlignment(Qt.AlignCenter)
        self.__butNext = QPushButton("›")
        self.__butNext.setObjectName("pageButton")
        self.__cbPageSize = QComboBox()
        self.__cbPageSize.setStyleSheet("min-width: 60px;")
        for size in ControlView.PAGE_SIZES:
            self.__cbPageSize.addItem(str(size), size)
        self.__cbPageSize.setCurrentIndex(1)
        footer_lay.addWidget(self.__lCount)
        footer_lay.addStretch()
        footer_lay.addWidget(self.__butPrev)
        footer_lay.addWidget(self.__lPage)
        footer_lay.addWidget(self.__butNext)
        footer_lay.addStretch()
        footer_lay.addWidget(self.__cbPageSize)
        card_lay.addLayout(footer_lay)

        self.__butAdd.clicked.connect(self.__ctrl.createControlUI)
        self.__cbMaterial.currentIndexChanged.connect(self.applyFilters)
        self.__cbStatus.currentIndexChanged.connect(self.applyFilters)
        self.__cbPeriod.currentIndexChanged.connect(self.applyFilters)
        self.__cbPageSize.currentIndexChanged.connect(self.applyFilters)
        self.__butPrev.clicked.connect(self.previousPage)
        self.__butNext.clicked.connect(self.nextPage)
        self.__grid.doubleClicked.connect(lambda: self.__ctrl.updateControlUI())

        self.displayList(controls_list)

    def displayList(self, controls_list:list):
        '''!
        Charge (ou recharge) la liste des contrôles et met à jour le filtre des matériels
        @param controls_list liste d'objets Control
        '''
        self.__controls = list(controls_list)
        selected = self.__cbMaterial.currentData()
        self.__cbMaterial.blockSignals(True)
        self.__cbMaterial.clear()
        self.__cbMaterial.addItem("Tous les matériels", None)
        for material_id in sorted({c.getMaterialId() for c in self.__controls}):
            self.__cbMaterial.addItem("Matériel n°" + str(material_id), material_id)
        index = self.__cbMaterial.findData(selected)
        self.__cbMaterial.setCurrentIndex(index if index >= 0 else 0)
        self.__cbMaterial.blockSignals(False)
        self.__page = 0
        self.__refresh()

    def applyFilters(self):
        '''!
        Réaffiche la liste à partir de la première page après un changement de filtre
        '''
        self.__page = 0
        self.__refresh()

    def previousPage(self):
        '''!
        Affiche la page précédente
        '''
        self.__page -= 1
        self.__refresh()

    def nextPage(self):
        '''!
        Affiche la page suivante
        '''
        self.__page += 1
        self.__refresh()

    def getFilteredControls(self) -> list:
        '''!
        Applique les filtres matériel, statut et période à la liste des contrôles
        @return liste des contrôles retenus
        '''
        start_date, end_date = ControlView.getPeriodBounds(self.__cbPeriod.currentData())
        return [c for c in self.__controls
                if c.matchesFilter(self.__cbMaterial.currentData(), self.__cbStatus.currentData(),
                                   start_date, end_date)]

    @staticmethod
    def getPeriodBounds(code:str, today:date=None) -> tuple:
        '''!
        Calcule les bornes de dates d'une période du filtre
        @param code code de la période (voir PERIODS)
        @param today date de référence (date du jour si None)
        @return tuple (date de début, date de fin), (None, None) pour toutes les périodes
        '''
        if today is None:
            today = date.today()
        if code == "last12":
            return today - timedelta(days=365), today
        if code == "thisYear":
            return date(today.year, 1, 1), date(today.year, 12, 31)
        if code == "lastYear":
            return date(today.year - 1, 1, 1), date(today.year - 1, 12, 31)
        return None, None

    def __refresh(self):
        '''!
        Remplit le tableau avec la page courante des contrôles filtrés
        '''
        filtered = self.getFilteredControls()
        page_size = self.__cbPageSize.currentData()
        page_count = max(1, (len(filtered) + page_size - 1) // page_size)
        self.__page = min(max(self.__page, 0), page_count - 1)

        self.__grid.setRowCount(0)
        self.__rowControls = filtered[self.__page * page_size:(self.__page + 1) * page_size]
        for control in self.__rowControls:
            self.addRow(control)

        self.__lCount.setText(str(len(filtered)) + (" résultat" if len(filtered) < 2 else " résultats"))
        self.__lPage.setText(str(self.__page + 1))
        self.__butPrev.setEnabled(self.__page > 0)
        self.__butNext.setEnabled(self.__page < page_count - 1)

    def addRow(self, control:Control):
        '''!
        Ajout d'une ligne dans le tableau des contrôles
        @param control contrôle à afficher
        '''
        row = self.__grid.rowCount()
        self.__grid.setRowCount(row + 1)
        status = control.getStatus()

        kind = "Contrôle exceptionnel" if control.getIsExceptional() else "Contrôle périodique"
        self.__grid.setCellWidget(row, 0, ControlView.__twoLines(
            "Matériel n°" + str(control.getMaterialId()), kind))
        self.__grid.setItem(row, 1, QTableWidgetItem(control.getDate().strftime("%d/%m/%Y")))
        self.__grid.setCellWidget(row, 2, ControlView.__twoLines(
            "Contrôleur n°" + str(control.getUserId()), ""))
        self.__grid.setCellWidget(row, 3, ControlView.__badge(status))

        next_item = QTableWidgetItem(control.getNextControlDate().strftime("%d/%m/%Y"))
        if status == Control.STATUS_LATE:
            next_item.setForeground(QColor("#c62828"))
            font = QFont()
            font.setBold(True)
            next_item.setFont(font)
        self.__grid.setItem(row, 4, next_item)
        self.__grid.setCellWidget(row, 5, self.__actions(control))

    @staticmethod
    def __twoLines(main:str, second:str) -> QLabel:
        '''!
        Crée une cellule sur deux lignes (texte principal et texte secondaire grisé)
        @param main texte principal
        @param second texte secondaire
        @return QLabel
        '''
        text = "<span style='color:#33475b'>" + main + "</span>"
        if second:
            text += "<br><span style='color:#8a94a3; font-size:11px'>" + second + "</span>"
        label = QLabel(text)
        label.setContentsMargins(8, 0, 0, 0)
        return label

    @staticmethod
    def __badge(status:str) -> QWidget:
        '''!
        Crée le badge coloré correspondant à un statut
        @param status statut du contrôle
        @return QWidget contenant le badge
        '''
        background, color, symbol = ControlView.STATUS_STYLES[status]
        badge = QLabel(symbol + "  " + status)
        badge.setStyleSheet("background:" + background + "; color:" + color
                            + "; border-radius:6px; padding:5px 10px; font-weight:bold;")
        cell = QWidget()
        lay = QHBoxLayout(cell)
        lay.setContentsMargins(4, 0, 0, 0)
        lay.addWidget(badge, 0, Qt.AlignVCenter)
        lay.addStretch()
        return cell

    def __actions(self, control:Control) -> QWidget:
        '''!
        Crée les boutons d'action d'une ligne : détail et menu modifier / supprimer
        @param control contrôle concerné par les actions
        @return QWidget contenant les boutons
        '''
        but_show = QToolButton()
        but_show.setIcon(ControlView.__eyeIcon())
        but_show.setIconSize(QSize(22, 22))
        but_show.setToolTip("Voir le détail")
        but_show.clicked.connect(lambda: self.__ctrl.showControlUI(control))

        but_menu = QToolButton()
        but_menu.setText("⋮")
        but_menu.setPopupMode(QToolButton.InstantPopup)
        menu = QMenu(but_menu)
        action_mod = menu.addAction(QIcon("icons/edit.png"), "Modifier")
        action_del = menu.addAction(QIcon("icons/delete.png"), "Supprimer")
        action_mod.triggered.connect(lambda: self.__ctrl.updateControlUI(control))
        action_del.triggered.connect(lambda: self.__ctrl.deleteControlUI(control))
        but_menu.setMenu(menu)

        cell = QWidget()
        lay = QHBoxLayout(cell)
        lay.setContentsMargins(4, 0, 0, 0)
        lay.addWidget(but_show)
        lay.addWidget(but_menu)
        lay.addStretch()
        return cell

    @staticmethod
    def __eyeIcon() -> QIcon:
        '''!
        Dessine l'icône "œil" du bouton de détail
        @return QIcon
        '''
        pixmap = QPixmap(22, 22)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(QColor(ControlView.MAIN_COLOR), 1.8))
        painter.drawEllipse(2, 6, 18, 10)
        painter.setBrush(QBrush(QColor(ControlView.MAIN_COLOR)))
        painter.drawEllipse(8, 8, 6, 6)
        painter.end()
        return QIcon(pixmap)

    def getSelectedControl(self):
        '''!
        Renvoie le contrôle sélectionné dans le tableau
        @return objet Control ou None si aucune sélection
        '''
        row = self.__grid.currentRow()
        if 0 <= row < len(self.__rowControls):
            return self.__rowControls[row]
        return None

    def showDetail(self, control:Control):
        '''!
        Affiche le détail d'un contrôle
        @param control contrôle à afficher
        '''
        QMessageBox.information(
            self,
            "Détail du contrôle",
            "Matériel n°" + str(control.getMaterialId())
            + "\nContrôleur n°" + str(control.getUserId())
            + "\nDate : " + control.getDate().strftime("%d/%m/%Y")
            + ("\nContrôle exceptionnel" if control.getIsExceptional() else "\nContrôle périodique")
            + "\nRésultat : " + control.getStatus()
            + "\nProchain contrôle : " + control.getNextControlDate().strftime("%d/%m/%Y")
            + "\n\nCompte rendu :\n" + (control.getReport() or "(aucun)")
        )

    def confirmDelete(self, control:Control) -> bool:
        '''!
        Demande confirmation avant suppression
        @param control contrôle à supprimer
        @return True si l'utilisateur confirme
        '''
        answer = QMessageBox.question(
            self,
            "Supprimer un contrôle",
            "Supprimer le contrôle du matériel n°" + str(control.getMaterialId())
            + " du " + control.getDate().strftime("%d/%m/%Y") + " ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        return answer == QMessageBox.Yes

    def showError(self, message:str):
        '''!
        Affiche un message d'erreur
        @param message texte à afficher
        '''
        QMessageBox.warning(self, "Erreur", message)