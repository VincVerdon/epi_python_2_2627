'''!
Tests unitaires de la classe métier Type
@author: Samson HOUNDEGLA
@version: 20261216

Lancement depuis le dossier gestion_epi :
    python3 -m unittest discover -s tests -t . -v
'''

import unittest
from model.Type import Type


class TypeTest(unittest.TestCase):
    '''!
    Teste la classe model.Type
    '''
    
    def testConstructorWithoutArguments(self):
        t = Type()
        self.assertIsNone(t.getId())
        self.assertIsNone(t.getName())
    
    def testConstructorWithNameOnly(self):
        t = Type("helmet")
        self.assertEqual("helmet", t.getName())
        self.assertIsNone(t.getId())
    
    def testConstructorWithNameAndId(self):
        t = Type("rope", 2)
        self.assertEqual("rope", t.getName())
        self.assertEqual(2, t.getId())
    
    def testSetName(self):
        t = Type("rope", 2)
        t.setName("harness")
        self.assertEqual("harness", t.getName())
        self.assertEqual(2, t.getId())
    
    def testSetId(self):
        t = Type("rope")
        t.setId(9)
        self.assertEqual(9, t.getId())
    
    def testStr(self):
        self.assertEqual("id = 5 ; name = ascender", str(Type("ascender", 5)))
    
    def testStrWithoutId(self):
        self.assertEqual("id = None ; name = helmet", str(Type("helmet")))


if __name__ == '__main__':
    unittest.main()
