from PyQt5.QtWidgets import QMessageBox

from model.AccountManagementModel import DeleteAccount, ListeAccounts


class AccountManagementController:
    def __init__(self, view):
        self.view = view
        view.creation.back_btn.clicked.connect(self.actualiser)
        view.suppression_demandee.connect(self.supprimer_compte)
        self.actualiser()

    def actualiser(self):
        self.view.afficher_comptes(ListeAccounts())

    def supprimer_compte(self, id_compte):
        reponse = QMessageBox.question(self.view, "Suppression",
                                       "Voulez-vous vraiment supprimer ce compte ?")
        if reponse != QMessageBox.Yes:
            return

        if not DeleteAccount(id_compte):
            QMessageBox.warning(self.view, "Suppression",
                                "Impossible de supprimer ce compte.")
        self.actualiser()