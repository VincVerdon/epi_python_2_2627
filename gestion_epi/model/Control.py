'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261226
'''

import calendar
from datetime import date, timedelta


class Control():
    '''!
    Classe métier représentant un contrôle périodique (control) d'un matériel EPI.
    Un contrôle est identifié par le triplet (id du contrôleur, id du matériel, date).
    '''

    ## Périodicité par défaut des contrôles, en mois
    DEFAULT_PERIODICITY = 12
    ## Nombre de jours avant l'échéance à partir duquel le contrôle est "bientôt dû"
    SOON_DELAY = 30

    ## Statut : prochain contrôle encore éloigné
    STATUS_OK = "Conforme"
    ## Statut : prochain contrôle dans moins de SOON_DELAY jours
    STATUS_SOON = "Bientôt dû"
    ## Statut : date du prochain contrôle dépassée
    STATUS_LATE = "En retard"

    def __init__(self, material_id:int=None, user_id:int=None, control_date:date=None,
                 report:str="", is_exceptional:bool=False):
        '''!
        Constructeur
        @param material_id id du matériel contrôlé
        @param user_id id de l'utilisateur ayant réalisé le contrôle
        @param control_date date du contrôle
        @param report compte rendu du contrôle
        @param is_exceptional True si contrôle exceptionnel (hors périodicité)
        '''
        self.__materialId = material_id
        self.__userId = user_id
        self.__date = control_date
        self.__report = report
        self.__isExceptional = is_exceptional

    def __str__(self) -> str:
        return ("material id = " + str(self.__materialId)
                + " ; user id = " + str(self.__userId)
                + " ; date = " + str(self.__date)
                + " ; report = " + str(self.__report)
                + " ; exceptional = " + str(self.__isExceptional))

    def __eq__(self, other) -> bool:
        '''!
        Deux contrôles sont égaux s'ils ont la même clé (matériel, contrôleur, date)
        '''
        if not isinstance(other, Control):
            return False
        return self.getKey() == other.getKey()

    def getMaterialId(self):
        return self.__materialId

    def getUserId(self):
        return self.__userId

    def getDate(self):
        return self.__date

    def getReport(self):
        return self.__report

    def getIsExceptional(self):
        return self.__isExceptional

    def setMaterialId(self, value):
        self.__materialId = value

    def setUserId(self, value):
        self.__userId = value

    def setDate(self, value):
        self.__date = value

    def setReport(self, value):
        self.__report = value

    def setIsExceptional(self, value):
        self.__isExceptional = value

    def getKey(self) -> str:
        '''!
        Construit la clé utilisée par l'API REST pour identifier le contrôle
        @return chaîne "idControleur-idMateriel-AAAA-MM-JJ"
        @exception ValueError si un élément de la clé est manquant
        '''
        if self.__materialId is None or self.__userId is None or self.__date is None:
            raise ValueError("Clé du contrôle incomplète")
        return str(self.__userId) + "-" + str(self.__materialId) + "-" + self.__date.isoformat()

    @staticmethod
    def parseKey(key:str) -> tuple:
        '''!
        Décompose une clé construite par getKey()
        @param key chaîne "idControleur-idMateriel-AAAA-MM-JJ"
        @return tuple (id contrôleur, id matériel, date)
        @exception ValueError si la clé est mal formée
        '''
        parts = key.split("-", 2)
        if len(parts) != 3:
            raise ValueError("Clé de contrôle mal formée : " + key)
        return int(parts[0]), int(parts[1]), date.fromisoformat(parts[2])

    def getNextControlDate(self, periodicity:int=DEFAULT_PERIODICITY) -> date:
        '''!
        Calcule la date du prochain contrôle
        @param periodicity périodicité des contrôles en mois
        @return date du contrôle + periodicity mois (jour ramené au dernier jour du mois si besoin)
        @exception ValueError si la date est absente ou la périodicité non strictement positive
        '''
        if self.__date is None:
            raise ValueError("Date du contrôle absente")
        if periodicity <= 0:
            raise ValueError("La périodicité doit être strictement positive")
        month_index = self.__date.month - 1 + periodicity
        year = self.__date.year + month_index // 12
        month = month_index % 12 + 1
        day = min(self.__date.day, calendar.monthrange(year, month)[1])
        return date(year, month, day)

    def getStatus(self, periodicity:int=DEFAULT_PERIODICITY, today:date=None) -> str:
        '''!
        Détermine le statut du matériel vis-à-vis de ce contrôle
        @param periodicity périodicité des contrôles en mois
        @param today date de référence (date du jour si None)
        @return STATUS_OK, STATUS_SOON ou STATUS_LATE
        '''
        if today is None:
            today = date.today()
        next_date = self.getNextControlDate(periodicity)
        if next_date < today:
            return Control.STATUS_LATE
        if next_date - today <= timedelta(days=Control.SOON_DELAY):
            return Control.STATUS_SOON
        return Control.STATUS_OK

    def matchesFilter(self, material_id:int=None, status:str=None, start_date:date=None,
                      end_date:date=None, periodicity:int=DEFAULT_PERIODICITY, today:date=None) -> bool:
        '''!
        Indique si le contrôle correspond aux critères de filtrage
        @param material_id id du matériel recherché (None : tous)
        @param status statut recherché (None : tous)
        @param start_date date de contrôle minimale incluse (None : pas de borne)
        @param end_date date de contrôle maximale incluse (None : pas de borne)
        @param periodicity périodicité des contrôles en mois
        @param today date de référence pour le statut (date du jour si None)
        @return True si tous les critères renseignés sont respectés
        '''
        if material_id is not None and self.__materialId != material_id:
            return False
        if status is not None and self.getStatus(periodicity, today) != status:
            return False
        if start_date is not None and self.__date < start_date:
            return False
        if end_date is not None and self.__date > end_date:
            return False
        return True

    def toDict(self) -> dict:
        '''!
        Convertit le contrôle en dictionnaire au format JSON de l'API
        @return dictionnaire avec les clés id_user, id_material, date, report, is_exceptional
        '''
        return {
            "id_user": self.__userId,
            "id_material": self.__materialId,
            "date": self.__date.isoformat() if self.__date is not None else None,
            "report": self.__report,
            "is_exceptional": self.__isExceptional
        }

    def toUpdateDict(self) -> dict:
        '''!
        Convertit les seuls attributs modifiables au format JSON attendu par la requête PUT de l'API
        @return dictionnaire avec les clés report et is_exceptional
        @note La clé (contrôleur, matériel, date) n'est pas modifiable
        '''
        return {
            "report": self.__report,
            "is_exceptional": self.__isExceptional
        }

    @staticmethod
    def fromDict(data:dict):
        '''!
        Construit un contrôle à partir d'un dictionnaire issu du JSON de l'API
        @param data dictionnaire avec les clés id_user, id_material, date, report, is_exceptional
        @return objet Control
        '''
        control_date = data.get("date")
        if control_date:
            control_date = date.fromisoformat(str(control_date)[:10])
        else:
            control_date = None
        return Control(
            int(data["id_material"]) if data.get("id_material") is not None else None,
            int(data["id_user"]) if data.get("id_user") is not None else None,
            control_date,
            data.get("report") or "",
            str(data.get("is_exceptional")) in ("1", "True", "true")
        )