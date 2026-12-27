'''!
@file UserApi.py
@brief Accès à l'API REST pour les utilisateurs.
'''

import json

import requests

from api.Api import Api
from model.User import User


class UserApi(Api):
    '''!
    @brief Connexion, liste, création et suppression des comptes.
    '''

    def __init__(self, auth: tuple = None):
        '''!
        @brief Constructeur.
        @param auth Couple (identifiant, mot de passe) d'un administrateur.
        '''
        super().__init__()
        self.__auth = auth

    def __toUser(self, data: dict) -> User:
        '''!
        @brief Convertit un objet JSON en User.
        @param data Objet reçu de l'API.
        @return Utilisateur.
        '''
        return User(data["first_name"], data["last_name"], data["login"],
                    data["role"], data["id"])

    def checkLogin(self, login: str, password: str):
        '''!
        @brief Vérifie des identifiants.
        @param login Identifiant.
        @param password Mot de passe.
        @return User si les identifiants sont bons, None sinon.
        '''
        data = json.dumps({"login": login, "password": password})
        response = requests.post(self._url + "/login", data, timeout=5)
        if not response.ok:
            return None
        return self.__toUser(response.json())

    def readAll(self):
        '''!
        @brief Liste les comptes (administrateur seulement).
        @return Liste de User, ou None si l'API refuse ou échoue.
        '''
        response = requests.get(self._url + "/users", auth=self.__auth, timeout=5)
        if not response.ok:
            return None
        return [self.__toUser(data) for data in response.json()]

    def create(self, user: User, password: str) -> bool:
        '''!
        @brief Crée un compte. Le serveur impose le rôle Utilisateur.
        @param user Compte à créer.
        @param password Mot de passe choisi.
        @return True si le compte est créé.
        '''
        data = json.dumps({"first_name": user.getFirstName(),
                           "last_name": user.getLastName(),
                           "login": user.getLogin(),
                           "password": password})
        response = requests.post(self._url + "/users", data, timeout=5)
        return response.ok

    def delete(self, id: int) -> bool:
        '''!
        @brief Supprime un compte (administrateur seulement).
        @param id Numéro du compte.
        @return True si le compte est supprimé.
        '''
        response = requests.delete(self._url + "/users/" + str(id),
                                   auth=self.__auth, timeout=5)
        return response.ok
