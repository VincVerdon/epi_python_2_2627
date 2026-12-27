'''!
@file AccountCreationCtrl.py
@brief Contrôleur de la page d'inscription.
'''

from PyQt5.QtWidgets import QLineEdit, QMessageBox

from api.UserApi import UserApi
from model.User import User


class AccountCreationController:
    '''!
    @brief Gère la création d'un compte.
    '''

    def __init__(self, view):
        '''!
        @brief Constructeur.
        @param view Page d'inscription.
        '''
        self.view = view
        view.passwordInput.setEchoMode(QLineEdit.Password)
        for field in (view.firstNameInput, view.lastNameInput, view.loginInput):
            field.setMaxLength(40)
        view.createBtn.clicked.connect(self.createAccount)

    def createAccount(self):
        '''!
        @brief Contrôle les champs puis demande la création à l'API.
        '''
        first_name = self.view.firstNameInput.text().strip()
        last_name = self.view.lastNameInput.text().strip()
        login = self.view.loginInput.text().strip()
        password = self.view.passwordInput.text()

        if not first_name or not last_name or not login or not password:
            QMessageBox.warning(self.view, "Inscription", "Veuillez remplir tous les champs.")
            return

        if UserApi().create(User(first_name, last_name, login), password):
            QMessageBox.information(self.view, "Inscription", "Compte créé !")
            for field in (self.view.firstNameInput, self.view.lastNameInput,
                          self.view.loginInput, self.view.passwordInput):
                field.clear()
        else:
            QMessageBox.warning(self.view, "Inscription",
                                "Compte non créé (identifiant déjà pris ?).")
