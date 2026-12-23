'''!
@author: Samson HOUNDEGLA
@version: 20261223
'''

import requests
from api.TypeApi import TypeApi
from model.Type import Type
from view.TypeView import TypeView
from view.TypeEditView import TypeEditView
from PyQt5.QtWidgets import QMessageBox


class TypeCtrl():
    '''!
    Contrôleur pour les vues des types de matériel
    @see view.TypeView
    @see view.TypeEditView
    '''
    
    def __init__(self):
        '''!
        Constructeur
        '''
        self.__api = TypeApi()
        self.__view = None
        self.__form = None
    
    
    def showUI(self):
        '''!
        Affiche la vue principale de gestion des types
        '''
        self.__view = TypeView(self, self.getTypesList())
    
    
    def getTypesList(self):
        '''!
        Récupère la liste des types
        @return: liste d'objets Type (vide si l'API est injoignable)
        '''
        res = self.__call(self.__api.readAll)
        if res is None:
            res = []
        return res
    
    
    def refresh(self):
        '''!
        Recharge la liste affichée dans la vue principale
        '''
        self.__view.displayList(self.getTypesList())
    
    
    def createTypeUI(self):
        '''!
        Affichage fenêtre de création d'un nouveau type
        '''
        self.__form = TypeEditView(self)
    
    
    def createTypeProcess(self):
        '''!
        Traitement des données de la fenêtre de création d'un type
        '''
        t = self.__form.getType()
        if not self.__nameIsValid(t):
            return
        res = self.__call(self.__api.create, t)
        if res is None:
            return
        if res:
            self.__form.destroy()
            self.refresh()
        else:
            QMessageBox.warning(self.__form, "Création impossible", "L'API a refusé la création du type.")
    
    
    def updateTypeUI(self):
        '''!
        Affichage fenêtre de modification du type sélectionné dans la liste
        '''
        t = self.__view.getSelectedType()
        if t is None:
            QMessageBox.information(self.__view, "Modifier un type", "Sélectionnez d'abord un type dans la liste.")
            return
        self.__form = TypeEditView(self, t)
    
    
    def updateTypeProcess(self):
        '''!
        Traitement des données de la fenêtre de modification d'un type
        '''
        t = self.__form.getType()
        if not self.__nameIsValid(t):
            return
        res = self.__call(self.__api.update, t)
        if res is None:
            return
        if res:
            self.__form.destroy()
            self.refresh()
        else:
            QMessageBox.warning(self.__form, "Modification impossible", "L'API a refusé la modification (type introuvable ou nom invalide).")
    
    
    def destroyTypeEditUI(self):
        '''!
        Fermeture de la fenêtre d'édition d'un type
        @see updateTypeUI
        @see createTypeUI
        '''
        self.__form.destroy()
    
    
    def deleteTypeUI(self):
        '''!
        Suppression du type sélectionné dans la liste, après confirmation
        '''
        t = self.__view.getSelectedType()
        if t is None:
            QMessageBox.information(self.__view, "Supprimer un type", "Sélectionnez d'abord un type dans la liste.")
            return
        answer = QMessageBox.question(
            self.__view,
            "Supprimer un type",
            "Supprimer le type « " + str(t.getName()) + " » ?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No)
        if answer != QMessageBox.Yes:
            return
        res = self.__call(self.__api.delete, t.getId())
        if res is None:
            return
        if not res:
            QMessageBox.warning(self.__view, "Suppression impossible",
                "Suppression impossible : le type n'existe plus ou est encore utilisé par un modèle.")
        self.refresh()
    
    
    def __nameIsValid(self, t:Type) -> bool:
        '''!
        Contrôle que le nom saisi n'est pas vide
        @param t: le type saisi dans le formulaire
        @return: True si le nom est valide, sinon False (un message est affiché)
        '''
        if t.getName() == "":
            QMessageBox.warning(self.__form, "Saisie incomplète", "Le nom du type est obligatoire.")
            return False
        return True
    
    
    def __call(self, action, *args):
        '''!
        Appelle l'API en affichant un message si elle est injoignable
        @param action: la méthode de TypeApi à appeler
        @param args: les arguments de cette méthode
        @return: résultat de l'appel, ou None en cas d'erreur de connexion
        '''
        try:
            return action(*args)
        except requests.exceptions.RequestException:
            QMessageBox.warning(None, "Erreur de connexion",
                "Impossible de joindre l'API. Vérifiez config/config_api.py et le serveur Web.")
            return None
