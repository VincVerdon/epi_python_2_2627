'''!
@file User.py
@brief Classe métier représentant un utilisateur.
'''


class User():
    '''!
    @brief Utilisateur de l'application, sans son mot de passe.
    '''

    def __init__(self, first_name: str, last_name: str, login: str,
                 role: str = "Utilisateur", id: int = None):
        '''!
        @brief Constructeur.
        @param first_name Prénom.
        @param last_name Nom.
        @param login Identifiant.
        @param role Rôle.
        @param id Numéro en base.
        '''
        self.__id = id
        self.__firstName = first_name
        self.__lastName = last_name
        self.__login = login
        self.__role = role

    def getId(self) -> int:
        '''!
        @return Numéro en base.
        '''
        return self.__id

    def getFirstName(self) -> str:
        '''!
        @return Prénom.
        '''
        return self.__firstName

    def getLastName(self) -> str:
        '''!
        @return Nom.
        '''
        return self.__lastName

    def getLogin(self) -> str:
        '''!
        @return Identifiant.
        '''
        return self.__login

    def getRole(self) -> str:
        '''!
        @return Rôle.
        '''
        return self.__role

    def isAdmin(self) -> bool:
        '''!
        @return True si l'utilisateur est administrateur.
        '''
        return self.__role == "Administrateur"
