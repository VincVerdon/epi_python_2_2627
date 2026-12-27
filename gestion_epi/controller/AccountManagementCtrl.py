'''!
@file AccountManagementCtrl.py
@brief Contrôleur de la page de gestion des comptes.
'''

from PyQt5.QtWidgets import QMessageBox

from api.UserApi import UserApi


class AccountManagementController:
    '''!
    @brief Affiche et supprime les comptes.
    '''

    def __init__(self, view, auth: tuple):
        '''!
        @brief Constructeur.
        @param view Page de gestion.
        @param auth Couple (identifiant, mot de passe) de l'administrateur.
        '''
        self.view = view
        self.api = UserApi(auth)
        view.creation.backBtn.clicked.connect(self.refresh)
        view.deleteRequested.connect(self.deleteAccount)
        self.refresh()

    def refresh(self):
        '''!
        @brief Recharge le tableau depuis l'API.
        '''
        users = self.api.readAll()
        if users is None:
            QMessageBox.warning(self.view, "Comptes", "Impossible de lire les comptes.")
            return
        self.view.showAccounts([(user.getId(), user.getFirstName(), user.getLastName(),
                                 user.getLogin(), user.getRole()) for user in users])

    def deleteAccount(self, account_id: int):
        '''!
        @brief Supprime un compte après confirmation.
        @param account_id Numéro du compte.
        '''
        answer = QMessageBox.question(self.view, "Suppression",
                                      "Voulez-vous vraiment supprimer ce compte ?")
        if answer != QMessageBox.Yes:
            return
        if not self.api.delete(account_id):
            QMessageBox.warning(self.view, "Suppression", "Impossible de supprimer ce compte.")
        self.refresh()
