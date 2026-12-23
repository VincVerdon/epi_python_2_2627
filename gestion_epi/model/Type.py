'''!
@author: Samson HOUNDEGLA
@version: 20261223
'''

class Type():
    '''!
    Classe métier représentant les types de matériel (type)
    Exemples : mousqueton, corde, casque...
    '''
    
    def __init__(self, name:str=None, id:int=None):
        '''!
        Constructeur
        @param name: nom du type
        @param id: identifiant du type (None pour un nouveau type)
        '''
        self.__id = id
        self.__name = name
    
    
    def __str__(self) -> str:
        '''!
        Représentation texte d'un type
        @return: texte de la forme "id = 1 ; name = rope"
        '''
        return "id = " + str(self.__id) + " ; name = " + str(self.__name)
    
    
    def getId(self):
        '''!
        @return: identifiant du type
        '''
        return self.__id
    
    def getName(self):
        '''!
        @return: nom du type
        '''
        return self.__name
    
    def setId(self, value):
        '''!
        @param value: nouvel identifiant
        '''
        self.__id = value
        
    def setName(self, value):
        '''!
        @param value: nouveau nom
        '''
        self.__name = value
