'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261125
'''

from PyQt5.QtWidgets import QPushButton, QGridLayout, QWidget, QLabel, QHBoxLayout,\
    QVBoxLayout, QSpinBox, QDateEdit, QTextEdit, QCheckBox, QMessageBox
from PyQt5.QtCore import QDate
from PyQt5.Qt import QIcon, Qt
from model.Control import Control


class ControlEditView(QWidget):
    '''!
    Vue permettant la création ou la modification d'un contrôle périodique
    @note En modification, la clé (matériel, contrôleur, date) n'est pas modifiable
    '''

    def __init__(self, ctrl, control:Control=None):
        '''!
        Constructeur
        @param ctrl contrôleur ControlCtrl
        @param control contrôle à modifier, None pour une création
        '''
        super().__init__()
        self.__ctrl = ctrl
        update = control is not None

        self.setWindowTitle("Modification d'un contrôle" if update else "Nouveau contrôle")
        self.setWindowIcon(QIcon("icons/epi.png"))

        self.__centralLay = QVBoxLayout()
        self.setLayout(self.__centralLay)
        self.__gridLay = QGridLayout()
        self.__centralLay.addLayout(self.__gridLay)

        self.__spMaterial = QSpinBox()
        self.__spMaterial.setRange(1, 999999)
        self.__spUser = QSpinBox()
        self.__spUser.setRange(1, 999999)
        self.__edDate = QDateEdit(QDate.currentDate())
        self.__edDate.setCalendarPopup(True)
        self.__edDate.setDisplayFormat("dd/MM/yyyy")
        self.__edReport = QTextEdit()
        self.__cbExceptional = QCheckBox("Contrôle exceptionnel")

        self.__gridLay.addWidget(QLabel("N° matériel : "), 0, 0, Qt.AlignRight)
        self.__gridLay.addWidget(self.__spMaterial, 0, 1)
        self.__gridLay.addWidget(QLabel("N° contrôleur : "), 1, 0, Qt.AlignRight)
        self.__gridLay.addWidget(self.__spUser, 1, 1)
        self.__gridLay.addWidget(QLabel("Date : "), 2, 0, Qt.AlignRight)
        self.__gridLay.addWidget(self.__edDate, 2, 1)
        self.__gridLay.addWidget(QLabel("Compte rendu : "), 3, 0, Qt.AlignRight | Qt.AlignTop)
        self.__gridLay.addWidget(self.__edReport, 3, 1)
        self.__gridLay.addWidget(self.__cbExceptional, 4, 1)

        if update:
            self.__spMaterial.setValue(control.getMaterialId())
            self.__spUser.setValue(control.getUserId())
            d = control.getDate()
            self.__edDate.setDate(QDate(d.year, d.month, d.day))
            self.__edReport.setPlainText(control.getReport())
            self.__cbExceptional.setChecked(control.getIsExceptional())
            self.__spMaterial.setEnabled(False)
            self.__spUser.setEnabled(False)
            self.__edDate.setEnabled(False)

        self.__buttonLay = QHBoxLayout()
        self.__centralLay.addLayout(self.__buttonLay)
        self.__butValid = QPushButton("OK")
        self.__butAbort = QPushButton("Annuler")
        self.__buttonLay.addWidget(self.__butValid)
        self.__buttonLay.addWidget(self.__butAbort)

        self.__butAbort.clicked.connect(self.__ctrl.destroyControlEditUI)
        if update:
            self.__butValid.clicked.connect(self.__ctrl.updateControlProcess)
        else:
            self.__butValid.clicked.connect(self.__ctrl.createControlProcess)

        self.show()

    def getControl(self) -> Control:
        '''!
        Permet de récupérer le contrôle saisi
        @return contrôle créé / modifié
        '''
        return Control(
            self.__spMaterial.value(),
            self.__spUser.value(),
            self.__edDate.date().toPyDate(),
            self.__edReport.toPlainText(),
            self.__cbExceptional.isChecked()
        )

    def showError(self, message:str):
        '''!
        Affiche un message d'erreur
        @param message texte à afficher
        '''
        QMessageBox.warning(self, "Erreur", message)
