'''!
@author: Samson HOUNDEGLA
@version: 20261218
'''

from PyQt5.QtWidgets import QPushButton, QGridLayout, QWidget,\
    QLabel, QHBoxLayout, QVBoxLayout, QLineEdit
from PyQt5.Qt import QIcon, Qt
from model.Type import Type


class TypeEditView(QWidget):
    '''!
    Vue permettant la création ou la modification d'un type
    '''
    
    def __init__(self, ctrl, t:Type=None):
        '''!
        Constructeur
        @param ctrl: contrôleur TypeCtrl
        @param t: type à modifier (None pour une création)
        '''
        super().__init__()
        #stockage du contrôleur
        self.__ctrl = ctrl
        update = t is not None
        
        #parametrage de la fenetre
        self.setObjectName("editForm")
        self.setMinimumWidth(360)
        self.setWindowTitle("Edition des types")
        win_ico = QIcon("icons/epi.png")
        self.setWindowIcon(win_ico)
        
        #Contenu fenêtre
        self.__centralLay = QVBoxLayout()
        self.setLayout(self.__centralLay)
        self.__gridLay =  QGridLayout()
        self.__centralLay.addLayout(self.__gridLay)
        lId = QLabel("Numéro : ")
        lName = QLabel("Nom : ")
        self.__edId = QLineEdit()
        self.__edId.setReadOnly(True)
        self.__edName = QLineEdit()
        self.__gridLay.addWidget(lName, 1, 0, Qt.AlignRight)
        self.__gridLay.addWidget(self.__edName, 1, 1)
        if update :
            #Cas où on est en modification pas en création
            self.__edId.setText(str(t.getId()))
            self.__edName.setText(str(t.getName()))
            self.__gridLay.addWidget(lId, 0, 0, Qt.AlignRight)
            self.__gridLay.addWidget(self.__edId, 0, 1)
        
        self.__buttonLay = QHBoxLayout()
        self.__centralLay.addLayout(self.__buttonLay)
        self.__butValid = QPushButton("OK")
        self.__butAbort = QPushButton("Annuler")
        self.__butValid.setProperty("primary", True)
        self.__buttonLay.addWidget(self.__butValid)
        self.__buttonLay.addWidget(self.__butAbort)
        
        #Gestion des événements pour les différentes actions
        self.__butAbort.clicked.connect(self.__ctrl.destroyTypeEditUI)
        if update :
            self.__butValid.clicked.connect(self.__ctrl.updateTypeProcess)
        else :
            self.__butValid.clicked.connect(self.__ctrl.createTypeProcess)
        
        #Affichage vue
        self.show()
    
    
    def getType(self) -> Type:
        '''!
        Permet de récupérer le type qui a été édité
        @return: type créé / modifié (id None en création)
        '''
        id_text = self.__edId.text().strip()
        id = int(id_text) if id_text.isdigit() else None
        return Type(self.__edName.text().strip(), id)
