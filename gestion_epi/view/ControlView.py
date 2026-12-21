'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261125
'''

from PyQt5.QtWidgets import QMainWindow, QToolBar, QTableWidget, QTableWidgetItem,\
    QAbstractItemView, QMessageBox
from PyQt5.QtGui import QColor
from PyQt5.Qt import QIcon
from model.Control import Control
from controller.ControlCtrl import ControlCtrl


class ControlView(QMainWindow):
    '''!
    Vue principale affichant la liste des contrôles périodiques
    et permettant ajout, modification et suppression
    '''

    ## Couleur associée à chaque statut
    STATUS_COLORS = {
        Control.STATUS_OK: QColor(220, 245, 225),
        Control.STATUS_SOON: QColor(255, 236, 200),
        Control.STATUS_LATE: QColor(255, 215, 215)
    }

    def __init__(self, ctrl:ControlCtrl, controls_list:list):
        '''!
        Constructeur
        @param ctrl contrôleur ControlCtrl
        @param controls_list liste des contrôles à afficher
        '''
        super().__init__()
        self.__ctrl = ctrl
        self.__controls = []

        self.setWindowTitle("Contrôles périodiques")
        self.setWindowIcon(QIcon("icons/epi.png"))
        self.resize(900, 400)

        self.__bar = QToolBar("Barre d'outils")
        self.addToolBar(self.__bar)
        self.__actionNew = self.__bar.addAction(QIcon("icons/new.png"), "&Ajouter un contrôle")
        self.__actionMod = self.__bar.addAction(QIcon("icons/edit.png"), "&Modifier le contrôle")
        self.__actionDel = self.__bar.addAction(QIcon("icons/delete.png"), "&Supprimer le contrôle")

        self.__actionNew.triggered.connect(self.__ctrl.createControlUI)
        self.__actionMod.triggered.connect(self.__ctrl.updateControlUI)
        self.__actionDel.triggered.connect(self.__ctrl.deleteControlUI)

        self.__grid = QTableWidget(self)
        self.setCentralWidget(self.__grid)
        self.__grid.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.__grid.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.__grid.setSelectionMode(QAbstractItemView.SingleSelection)
        self.__grid.setColumnCount(7)
        self.__grid.setHorizontalHeaderLabels(["N° matériel", "Date du contrôle", "N° contrôleur",
                                               "Résultat", "Prochain contrôle", "Exceptionnel",
                                               "Compte rendu"])
        self.__grid.verticalHeader().setVisible(False)
        self.__grid.horizontalHeader().setStretchLastSection(True)
        self.__grid.doubleClicked.connect(self.__ctrl.updateControlUI)

        self.displayList(controls_list)
        self.show()

    def addRow(self, control:Control):
        '''!
        Ajout d'une ligne dans la liste des contrôles à afficher
        @param control contrôle à afficher
        '''
        row = self.__grid.rowCount()
        self.__grid.setRowCount(row + 1)
        status = control.getStatus()
        values = [
            str(control.getMaterialId()),
            control.getDate().strftime("%d/%m/%Y"),
            str(control.getUserId()),
            status,
            control.getNextControlDate().strftime("%d/%m/%Y"),
            "Oui" if control.getIsExceptional() else "Non",
            control.getReport()
        ]
        for col, value in enumerate(values):
            self.__grid.setItem(row, col, QTableWidgetItem(value))
        self.__grid.item(row, 3).setBackground(ControlView.STATUS_COLORS[status])

    def displayList(self, controls_list:list):
        '''!
        Affiche (ou réaffiche) la liste des contrôles à l'écran
        @param controls_list liste d'objets Control
        '''
        self.__grid.setRowCount(0)
        self.__controls = list(controls_list)
        for control in self.__controls:
            self.addRow(control)
        self.__grid.resizeColumnsToContents()

    def getSelectedControl(self):
        '''!
        Renvoie le contrôle sélectionné dans la liste
        @return objet Control ou None si aucune sélection
        '''
        row = self.__grid.currentRow()
        if 0 <= row < len(self.__controls):
            return self.__controls[row]
        return None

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
