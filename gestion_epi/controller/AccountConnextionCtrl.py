from PyQt5.QtWidgets import QLineEdit, QMessageBox

from model.AccountConnectionModel import VerificationAccount
from view.AccountManagementView import GestionComptesPage
from view.AccountCreationView import CreationPage


class AccountConnectionController:
    def __init__(self, view):
        self.view = view
        view.password_input.setEchoMode(QLineEdit.Password)
        view.login_btn.clicked.connect(self.se_connecter)
        self.creation = CreationPage()
        view.register_btn.clicked.connect(self.ouvrir_inscription)
        self.creation.back_btn.clicked.connect(self.retour_connexion)

    def se_connecter(self):
        login = self.view.login_input.text()
        mot_de_passe = self.view.password_input.text()

        role = VerificationAccount(login, mot_de_passe)

        if role == "Administrateur":
            self.gestion = GestionComptesPage()
            self.gestion.show()
            self.view.close()
        elif role:
            QMessageBox.warning(self.view, "Connexion", "Page réservée aux administrateurs.")
        else:
            QMessageBox.warning(self.view, "Connexion", "Identifiant ou mot de passe incorrect.")
    
    def ouvrir_inscription(self):
        self.view.hide()
        self.creation.show()

    def retour_connexion(self):
        self.creation.hide()
        self.view.show()