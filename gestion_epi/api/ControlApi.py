'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261226
'''

import json
from api.Api import Api
from model.Control import Control


class ControlApi(Api):
    '''!
    Classe donnant accès à l'API REST distante
    pour la gestion des contrôles périodiques (route "controls")
    @note La ressource est identifiée par la clé "idControleur-idMateriel-AAAA-MM-JJ"
    @see model.Control.getKey
    '''

    ## Nom de la ressource dans l'API REST
    ROUTE = "controls"

    def __init__(self):
        '''!
        Constructeur
        @note: appel du constructeur parent obligatoire !
        '''
        super().__init__()

    def readAll(self) -> list:
        '''!
        Récupère la liste de tous les contrôles
        @return liste d'objets Control (vide si l'API ne répond pas)
        '''
        res = self._get(ControlApi.ROUTE)
        list_ctrl = []
        if res:
            for data in res:
                list_ctrl.append(Control.fromDict(data))
        return list_ctrl

    def read(self, key:str):
        '''!
        Récupère un contrôle à partir de sa clé
        @param key clé "idControleur-idMateriel-AAAA-MM-JJ"
        @return objet Control ou None si introuvable
        '''
        res = self._get(ControlApi.ROUTE + "/" + key)
        if res:
            return Control.fromDict(res)
        return None

    def readByMaterial(self, material_id:int) -> list:
        '''!
        Récupère l'historique des contrôles d'un matériel, du plus récent au plus ancien
        @param material_id id du matériel
        @return liste d'objets Control
        '''
        list_ctrl = [c for c in self.readAll() if c.getMaterialId() == material_id]
        list_ctrl.sort(key=lambda c: c.getDate(), reverse=True)
        return list_ctrl

    def create(self, control:Control):
        '''!
        Enregistre un nouveau contrôle
        @param control contrôle à créer
        @return True si l'API a accepté la requête, None sinon
        '''
        return self._post(ControlApi.ROUTE, json.dumps(control.toDict()))

    def update(self, control:Control):
        '''!
        Mise à jour d'un contrôle (compte rendu et caractère exceptionnel)
        @param control contrôle modifié ; sa clé désigne l'enregistrement à modifier
        @return True si l'API a accepté la requête, None sinon
        '''
        return self._put(ControlApi.ROUTE, json.dumps(control.toUpdateDict()), control.getKey())

    def delete(self, key:str):
        '''!
        Suppression d'un contrôle
        @param key clé "idControleur-idMateriel-AAAA-MM-JJ"
        @return True si l'API a accepté la requête, None sinon
        '''
        return self._del(ControlApi.ROUTE, key)