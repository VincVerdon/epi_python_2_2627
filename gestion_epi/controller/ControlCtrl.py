'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261226
'''

from api.ControlApi import ControlApi
from view.ControlEditView import ControlEditView


class ControlCtrl():
    '''!
    Contrôleur pour les vues des contrôles périodiques
    @see view.ControlView
    @see view.ControlEditView
    '''

    def __init__(self):
        '''!
        Constructeur
        '''
        self.__listView = None
        self.__controlForm = None

    def setListView(self, view):
        '''!
        Mémorise la vue liste afin de pouvoir la rafraîchir
        @param view vue ControlView
        '''
        self.__listView = view

    def getControlsList(self) -> list:
        '''!
        Récupère la liste des contrôles, du plus récent au plus ancien
        @return liste d'objets Control
        '''
        api = ControlApi()
        list_ctrl = api.readAll()
        list_ctrl.sort(key=lambda c: c.getDate(), reverse=True)
        return list_ctrl

    def refreshList(self):
        '''!
        Recharge la liste des contrôles dans la vue liste
        '''
        if self.__listView is not None:
            self.__listView.displayList(self.getControlsList())

    def createControlUI(self):
        '''!
        Affichage de la fenêtre de création d'un contrôle
        '''
        self.__controlForm = ControlEditView(self)

    def createControlProcess(self):
        '''!
        Traitement des données de la fenêtre de création d'un contrôle
        '''
        control = self.__controlForm.getControl()
        api = ControlApi()
        if api.create(control):
            self.__controlForm.destroy()
            self.refreshList()
        else:
            self.__controlForm.showError("Le contrôle n'a pas pu être enregistré.")

    def showControlUI(self, control):
        '''!
        Affichage du détail d'un contrôle
        @param control contrôle à afficher
        '''
        self.__listView.showDetail(control)

    def updateControlUI(self, control=None):
        '''!
        Affichage de la fenêtre de modification d'un contrôle
        @param control contrôle à modifier (contrôle sélectionné dans la liste si None)
        '''
        if control is None:
            control = self.__listView.getSelectedControl()
        if control is None:
            self.__listView.showError("Sélectionnez d'abord un contrôle dans la liste.")
            return
        self.__controlForm = ControlEditView(self, control)

    def updateControlProcess(self):
        '''!
        Traitement des données de la fenêtre de modification d'un contrôle
        '''
        control = self.__controlForm.getControl()
        api = ControlApi()
        if api.update(control):
            self.__controlForm.destroy()
            self.refreshList()
        else:
            self.__controlForm.showError("Le contrôle n'a pas pu être modifié.")

    def destroyControlEditUI(self):
        '''!
        Fermeture de la fenêtre d'édition d'un contrôle
        @see createControlUI
        @see updateControlUI
        '''
        self.__controlForm.destroy()

    def deleteControlUI(self, control=None):
        '''!
        Suppression d'un contrôle, après confirmation
        @param control contrôle à supprimer (contrôle sélectionné dans la liste si None)
        '''
        if control is None:
            control = self.__listView.getSelectedControl()
        if control is None:
            self.__listView.showError("Sélectionnez d'abord un contrôle dans la liste.")
            return
        if self.__listView.confirmDelete(control):
            api = ControlApi()
            if api.delete(control.getKey()):
                self.refreshList()
            else:
                self.__listView.showError("Le contrôle n'a pas pu être supprimé.")