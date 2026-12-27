'''!
@file AccountConnextionCtrl.py
@brief Contrôleur de la page de connexion.
'''

from PyQt5.QtWidgets import QLineEdit, QMessageBox

from api.UserApi import UserApi
from controller.AccountManagementCtrl import AccountManagementController
from view.AccountCreationView import CreationPage
from view.AccountManagementView import AccountManagementPage


class AccountConnectionController:
    '''!
    @brief Gère la connexion et l'accès à l'inscription.
    '''

    def __init__(self, view):
        '''!
        @brief Constructeur.
        @param view Page de connexion.
        '''
        self.view = view
        self.creation = CreationPage()
        view.passwordInput.setEchoMode(QLineEdit.Password)
        view.loginBtn.clicked.connect(self.login)
        view.registerBtn.clicked.connect(self.openRegistration)
        self.creation.backBtn.clicked.connect(self.backToLogin)

    def login(self):
        '''!
        @brief Vérifie les identifiants et ouvre la gestion des comptes.
        '''
        login = self.view.loginInput.text()
        password = self.view.passwordInput.text()
        user = UserApi().checkLogin(login, password)

        if user is None:
            QMessageBox.warning(self.view, "Connexion", "Identifiant ou mot de passe incorrect.")
        elif not user.isAdmin():
            QMessageBox.warning(self.view, "Connexion", "Page réservée aux administrateurs.")
        else:
            self.management = AccountManagementPage()
            self.management.ctrl = AccountManagementController(self.management, (login, password))
            self.management.show()
            self.view.close()

    def openRegistration(self):
        '''!
        @brief Affiche la page d'inscription.
        '''
        self.view.hide()
        self.creation.show()

    def backToLogin(self):
        '''!
        @brief Revient à la page de connexion.
        '''
        self.creation.hide()
        self.view.show()
