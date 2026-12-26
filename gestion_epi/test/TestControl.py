'''!
@author: R. F. Ndanteng Mbakeu
@version: 20261226
'''

import unittest
from datetime import date
from model.Control import Control


class TestControl(unittest.TestCase):
    '''!
    Tests unitaires de la classe métier Control
    @note Lancement depuis gestion_epi : python3 -m unittest discover -s test -t .
    '''

    def setUp(self):
        '''!
        Contrôle de référence utilisé par les tests
        '''
        self.control = Control(4, 2, date(2024, 5, 15), "RAS", False)

    def testConstructorAndGetters(self):
        '''!
        Le constructeur affecte correctement chaque attribut
        '''
        self.assertEqual(self.control.getMaterialId(), 4)
        self.assertEqual(self.control.getUserId(), 2)
        self.assertEqual(self.control.getDate(), date(2024, 5, 15))
        self.assertEqual(self.control.getReport(), "RAS")
        self.assertFalse(self.control.getIsExceptional())

    def testDefaultValues(self):
        '''!
        Valeurs par défaut d'un contrôle vide
        '''
        empty = Control()
        self.assertIsNone(empty.getMaterialId())
        self.assertEqual(empty.getReport(), "")
        self.assertFalse(empty.getIsExceptional())

    def testSetters(self):
        '''!
        Les setters modifient bien les attributs
        '''
        self.control.setMaterialId(7)
        self.control.setUserId(3)
        self.control.setDate(date(2025, 1, 2))
        self.control.setReport("Gaine usée")
        self.control.setIsExceptional(True)
        self.assertEqual(self.control.getMaterialId(), 7)
        self.assertEqual(self.control.getUserId(), 3)
        self.assertEqual(self.control.getDate(), date(2025, 1, 2))
        self.assertEqual(self.control.getReport(), "Gaine usée")
        self.assertTrue(self.control.getIsExceptional())

    def testGetKey(self):
        '''!
        La clé combine contrôleur, matériel et date, dans l'ordre attendu par l'API
        '''
        self.assertEqual(self.control.getKey(), "2-4-2024-05-15")

    def testGetKeyIncomplete(self):
        '''!
        Une clé incomplète lève une exception
        '''
        with self.assertRaises(ValueError):
            Control(4, None, date(2024, 5, 15)).getKey()

    def testParseKey(self):
        '''!
        parseKey est l'inverse de getKey
        '''
        self.assertEqual(Control.parseKey(self.control.getKey()), (2, 4, date(2024, 5, 15)))
        with self.assertRaises(ValueError):
            Control.parseKey("mauvaise")

    def testEquality(self):
        '''!
        Deux contrôles de même clé sont égaux, quel que soit le compte rendu
        '''
        same = Control(4, 2, date(2024, 5, 15), "Autre texte", True)
        other = Control(4, 2, date(2024, 5, 16))
        self.assertEqual(self.control, same)
        self.assertNotEqual(self.control, other)
        self.assertNotEqual(self.control, "2-4-2024-05-15")

    def testNextControlDate(self):
        '''!
        Prochain contrôle = date + périodicité (12 mois par défaut)
        '''
        self.assertEqual(self.control.getNextControlDate(), date(2025, 5, 15))
        self.assertEqual(self.control.getNextControlDate(6), date(2024, 11, 15))
        self.assertEqual(self.control.getNextControlDate(24), date(2026, 5, 15))

    def testNextControlDateEndOfMonth(self):
        '''!
        Le jour est ramené au dernier jour du mois si nécessaire (31/08 + 6 mois, 29/02 + 12 mois)
        '''
        self.assertEqual(Control(1, 1, date(2024, 8, 31)).getNextControlDate(6), date(2025, 2, 28))
        self.assertEqual(Control(1, 1, date(2024, 2, 29)).getNextControlDate(), date(2025, 2, 28))

    def testNextControlDateErrors(self):
        '''!
        Date absente ou périodicité invalide : exception
        '''
        with self.assertRaises(ValueError):
            Control().getNextControlDate()
        with self.assertRaises(ValueError):
            self.control.getNextControlDate(0)

    def testStatus(self):
        '''!
        Statut selon la date de référence : conforme, bientôt dû (<= 30 jours), en retard
        '''
        self.assertEqual(self.control.getStatus(today=date(2025, 1, 1)), Control.STATUS_OK)
        self.assertEqual(self.control.getStatus(today=date(2025, 4, 15)), Control.STATUS_SOON)
        self.assertEqual(self.control.getStatus(today=date(2025, 5, 15)), Control.STATUS_SOON)
        self.assertEqual(self.control.getStatus(today=date(2025, 5, 16)), Control.STATUS_LATE)

    def testToDict(self):
        '''!
        Conversion au format JSON de l'API (nommage snake_case)
        '''
        self.assertEqual(self.control.toDict(), {
            "id_user": 2,
            "id_material": 4,
            "date": "2024-05-15",
            "report": "RAS",
            "is_exceptional": False
        })

    def testFromDict(self):
        '''!
        Construction depuis le JSON renvoyé par l'API PHP (valeurs en chaînes, booléen en "0"/"1")
        '''
        data = {"id_user": "2", "id_material": "4", "date": "2024-05-15 00:00:00",
                "report": None, "is_exceptional": "1"}
        control = Control.fromDict(data)
        self.assertEqual(control.getKey(), "2-4-2024-05-15")
        self.assertEqual(control.getReport(), "")
        self.assertTrue(control.getIsExceptional())

    def testDictRoundTrip(self):
        '''!
        toDict puis fromDict redonne un contrôle identique
        '''
        copy = Control.fromDict(self.control.toDict())
        self.assertEqual(copy, self.control)
        self.assertEqual(copy.getReport(), self.control.getReport())
        self.assertEqual(copy.getIsExceptional(), self.control.getIsExceptional())


    def testMatchesFilterNoCriteria(self):
        '''!
        Sans critère, le contrôle est toujours retenu
        '''
        self.assertTrue(self.control.matchesFilter())

    def testMatchesFilterMaterial(self):
        '''!
        Filtrage sur l'id du matériel
        '''
        self.assertTrue(self.control.matchesFilter(material_id=4))
        self.assertFalse(self.control.matchesFilter(material_id=5))

    def testMatchesFilterStatus(self):
        '''!
        Filtrage sur le statut calculé à une date de référence
        '''
        ref = date(2025, 6, 1)
        self.assertTrue(self.control.matchesFilter(status=Control.STATUS_LATE, today=ref))
        self.assertFalse(self.control.matchesFilter(status=Control.STATUS_OK, today=ref))

    def testMatchesFilterPeriod(self):
        '''!
        Filtrage sur la période, bornes incluses
        '''
        self.assertTrue(self.control.matchesFilter(start_date=date(2024, 5, 15), end_date=date(2024, 5, 15)))
        self.assertTrue(self.control.matchesFilter(start_date=date(2024, 1, 1)))
        self.assertFalse(self.control.matchesFilter(start_date=date(2024, 5, 16)))
        self.assertFalse(self.control.matchesFilter(end_date=date(2024, 5, 14)))

    def testMatchesFilterCombined(self):
        '''!
        Tous les critères doivent être respectés en même temps
        '''
        ref = date(2025, 6, 1)
        self.assertTrue(self.control.matchesFilter(4, Control.STATUS_LATE, date(2024, 1, 1), date(2024, 12, 31), today=ref))
        self.assertFalse(self.control.matchesFilter(4, Control.STATUS_LATE, date(2025, 1, 1), today=ref))

    def testFromDictBoolean(self):
        '''!
        is_exceptional accepté sous forme de vrai booléen JSON (format de l'API)
        '''
        data = {"id_user": 1, "id_material": 10, "date": "2026-12-18",
                "report": "Material in good condition", "is_exceptional": False}
        control = Control.fromDict(data)
        self.assertEqual(control.getKey(), "1-10-2026-12-18")
        self.assertFalse(control.getIsExceptional())
        data["is_exceptional"] = True
        self.assertTrue(Control.fromDict(data).getIsExceptional())

    def testToUpdateDict(self):
        '''!
        La requête PUT ne contient que les deux attributs modifiables
        '''
        self.assertEqual(self.control.toUpdateDict(), {"report": "RAS", "is_exceptional": False})

if __name__ == "__main__":
    unittest.main()