from PyQt5.QtWidgets import QLineEdit, QMessageBox

from model.AccountCreationModel import CreationAccount


class AccountCreationController:
    def __init__(self, view):
        self.view = view
        view.password_input.setEchoMode(QLineEdit.Password)

        # 40 caractères maximum, comme dans la table
        for champ in (view.prenom_input, view.nom_input, view.login_input):
            champ.setMaxLength(40)

        view.create_btn.clicked.connect(self.creer_compte)

    def creer_compte(self):
        prenom = self.view.prenom_input.text().strip()
        nom = self.view.nom_input.text().strip()
        login = self.view.login_input.text().strip()
        mot_de_passe = self.view.password_input.text()

        if not prenom or not nom or not login or not mot_de_passe:
            QMessageBox.warning(self.view, "Inscription", "Veuillez remplir tous les champs.")
            return

        if CreationAccount(prenom, nom, login, mot_de_passe):
            QMessageBox.information(self.view, "Inscription", "Compte créé !")
            for champ in (self.view.prenom_input, self.view.nom_input,
                          self.view.login_input, self.view.password_input):
                champ.clear()
        else:
            QMessageBox.warning(self.view, "Inscription", "Cet identifiant existe déjà.")