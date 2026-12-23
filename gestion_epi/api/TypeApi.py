'''!
@author: Samson HOUNDEGLA
@version: 20261223
'''

import json
from api.Api import Api
from model.Type import Type


class TypeApi(Api):
    '''!
    Classe donnant accès à l'API REST distante
    pour gestion des types de matériel
    '''
    
    ROUTE = 'types'
    
    def __init__(self):
        '''!
        Constructeur
        @note: appel du constructeur parent obligatoire !
        '''
        super().__init__()
    
    
    def readAll(self):
        '''!
        Récupère la liste des types
        @return: liste d'objets Type (liste vide si l'API répond une erreur)
        '''
        res = self._get(self.ROUTE)
        list_types = []
        if res is not None:
            for t in res:
                list_types.append(Type(t["name"], t["id"]))
        return list_types
    
    
    def create(self, t:Type) -> bool:
        '''!
        Enregistre un nouveau type
        @param t: type à créer
        @return: True si l'API a accepté la création
        '''
        res = self._post(self.ROUTE, self.__toJson(t))
        return res is True
    
    
    def update(self, t:Type) -> bool:
        '''!
        Mise à jour d'un type
        @param t: type à modifier (son id désigne le type en base)
        @return: True si l'API a accepté la modification
        '''
        res = self._put(self.ROUTE, self.__toJson(t), t.getId())
        return res is True
    
    
    def delete(self, id:int) -> bool:
        '''!
        Suppression d'un type
        @param id: identifiant du type à supprimer
        @return: True si supprimé, False sinon (type inconnu ou encore utilisé : 404 / 409)
        '''
        res = self._del(self.ROUTE, id)
        return res is True
    
    
    def __toJson(self, t:Type) -> str:
        '''!
        Construit le corps JSON envoyé à l'API
        @param t: le type à envoyer
        @return: le texte JSON, par exemple {"name": "rope"}
        @note: json.dumps échappe guillemets et accents (sortie ASCII)
        '''
        return json.dumps({"name": t.getName()})
