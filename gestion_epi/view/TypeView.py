'''!
@author: Samson HOUNDEGLA
@version: 20261223
'''

from PyQt5.QtWidgets import QMainWindow, QToolBar, QTableWidget, QTableWidgetItem, QAbstractItemView,\
    QWidget, QVBoxLayout, QLineEdit
from PyQt5.Qt import QIcon, Qt
from model.Type import Type
from view.Theme import buildPage, addFooter


class TypeView(QMainWindow):
    '''!
    Vue principale affichant la liste des types et permettant ajout, modification et suppression
    Le type à modifier ou supprimer est celui sélectionné dans la liste
    '''
    
    def __init__(self, ctrl, typesList:list):
        '''!
        Constructeur
        @param ctrl: contrôleur TypeCtrl
        @param typesList: liste d'objets Type à afficher
        '''
        super().__init__()
        #stockage du contrôleur
        self.__ctrl = ctrl
        self.__types = []
        
        #parametrage de la fenetre
        self.setWindowTitle("Gestion des types de matériel")
        
        #Ajout d'un icône
        win_ico = QIcon("icons/epi.png")
        self.setWindowIcon(win_ico)
        
        #Toolbar
        self.__bar = QToolBar("Barre d'outils")
        self.addToolBar(self.__bar)
        self.__actionNew = self.__bar.addAction(QIcon("icons/new.png"),"&Ajouter type")
        self.__actionMod = self.__bar.addAction(QIcon("icons/edit.png"),"&Modifier type")
        self.__actionDel = self.__bar.addAction(QIcon("icons/delete.png"),"&Supprimer type")
        
        #Gestion des événements pour les différentes actions
        self.__actionNew.triggered.connect(self.__ctrl.createTypeUI)
        self.__actionMod.triggered.connect(self.__ctrl.updateTypeUI)
        self.__actionDel.triggered.connect(self.__ctrl.deleteTypeUI)
        
        #zone centrale : recherche + tableau
        self.__grid = QTableWidget(self)
        self.__grid.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.__grid.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.__grid.setSelectionMode(QAbstractItemView.SingleSelection)
        self.__grid.setColumnCount(2)
        self.__grid.setHorizontalHeaderLabels(["numéro", "nom"])
        self.__grid.verticalHeader().setVisible(False)
        self.__grid.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
        self.__search = QLineEdit()
        self.__search.setPlaceholderText("Rechercher un type...")
        self.__search.textChanged.connect(self.__filter)
        
        content = QWidget()
        contentLay = QVBoxLayout(content)
        contentLay.setContentsMargins(0, 0, 0, 0)
        contentLay.addWidget(self.__search)
        contentLay.addWidget(self.__grid, 1)
        
        #En-tête, titre et pied de page communs à toutes les fenêtres
        self.setCentralWidget(buildPage(
            "Types de matériel",
            "Gérez la liste des types de matériel de spéléologie (mousqueton, corde, casque...).",
            content))
        addFooter(self)
        self.resize(720, 520)
        
        #Chargement de la liste dans la grille
        self.displayList(typesList)
        
        #Affichage vue
        self.show()
    
    
    def addRow(self, t:Type):
        '''!
        Ajout d'une ligne dans la liste des types à afficher
        @param t: le type à ajouter
        '''
        row = self.__grid.rowCount()
        self.__grid.setRowCount(row + 1)
        self.__grid.setItem(row, 0, QTableWidgetItem(str(t.getId())))
        self.__grid.setItem(row, 1, QTableWidgetItem(str(t.getName())))
    
    
    def displayList(self, typesList:list):
        '''!
        Affiche la liste des types à l'écran (remplace le contenu précédent)
        @param typesList: la liste des objets Type à afficher
        '''
        self.__types = list(typesList)
        self.__grid.setRowCount(0)
        for t in self.__types:
            self.addRow(t)
        self.__grid.horizontalHeader().setStretchLastSection(True)
        self.__grid.resizeColumnsToContents()
        self.__filter(self.__search.text())
    
    
    def getSelectedType(self):
        '''!
        @return: le type sélectionné dans la liste, ou None si aucune ligne n'est sélectionnée
        '''
        row = self.__grid.currentRow()
        if row < 0 or row >= len(self.__types):
            return None
        return self.__types[row]
    
    
    def __filter(self, text:str):
        '''!
        Masque les lignes dont le numéro ou le nom ne contient pas le texte recherché
        @param text: le texte saisi dans le champ de recherche
        '''
        text = text.strip().lower()
        for row in range(self.__grid.rowCount()):
            item_id = self.__grid.item(row, 0).text().lower()
            item_name = self.__grid.item(row, 1).text().lower()
            self.__grid.setRowHidden(row, text not in item_id and text not in item_name)
