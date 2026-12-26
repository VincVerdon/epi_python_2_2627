'''!
@author: V. Verdon, R. F. Ndanteng Mbakeu
@version: 20261226
'''

import sys
#from view.MainView import MainView
from view.ManufacturerView import ManufacturerView
from controller.ManufacturerCtrl import ManufacturerCtrl
from view.ControlView import ControlView
from controller.ControlCtrl import ControlCtrl


class MainCtrl():
    '''!
    Contrôleur gérant la fenêtre principe MainView
    @see view.MainView
    '''
    
    
    def __init__(self):
        '''
        Constructor
        '''
    
    
    def manufacturerUI(self):
        '''!
        Crée la vue de gestion des manufacturers
        @return vue ManufacturerView, à afficher dans la fenêtre principale
        @see view.ManufacturerView
        '''
        man_ctrl = ManufacturerCtrl()
        list = man_ctrl.getManufacturersList()
        self.__manView = ManufacturerView(man_ctrl, list)
        return self.__manView
    
    
    def controlUI(self):
        '''!
        Crée la vue de gestion des contrôles périodiques
        @return vue ControlView, à afficher dans la fenêtre principale
        @see view.ControlView
        '''
        ctrl_ctrl = ControlCtrl()
        list_ctrl = ctrl_ctrl.getControlsList()
        self.__ctrlView = ControlView(ctrl_ctrl, list_ctrl)
        ctrl_ctrl.setListView(self.__ctrlView)
        return self.__ctrlView
        
        
    def quit(self):
        '''!
        Gestion de la fermeture
        Doit permettre l'arrêt de l'application
        @note: provisoire, il faudra gérer la fermeture de l'appli plus proprement
        '''
        sys.exit(0)