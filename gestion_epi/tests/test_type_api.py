'''!
Tests unitaires de TypeApi (les appels HTTP sont simulés, aucun serveur nécessaire)
@author: Samson HOUNDEGLA
@version: 20261216

Lancement depuis le dossier gestion_epi :
    python3 -m unittest discover -s tests -t . -v
'''

import sys
import types
import json
import unittest
from unittest import mock

#Si config/config_api.py n'existe pas (non versionné), on simule la configuration
try:
    import config.config_api
except ImportError:
    fake_pkg = types.ModuleType("config")
    fake_pkg.__path__ = []
    fake_conf = types.ModuleType("config.config_api")
    fake_conf.HOST = "http://test"
    fake_conf.API_DIR = "/api"
    fake_pkg.config_api = fake_conf
    sys.modules["config"] = fake_pkg
    sys.modules["config.config_api"] = fake_conf

from api.TypeApi import TypeApi
from model.Type import Type


def response(ok=True, content=b''):
    '''!
    Fabrique une fausse réponse HTTP
    '''
    return mock.Mock(ok=ok, content=content)


class TypeApiTest(unittest.TestCase):
    '''!
    Teste api.TypeApi avec un module requests simulé
    '''
    
    def setUp(self):
        patcher = mock.patch("api.Api.requests")
        self.requests = patcher.start()
        self.addCleanup(patcher.stop)
        self.api = TypeApi()
    
    def testReadAll(self):
        self.requests.get.return_value = response(True, b'[{"id":1,"name":"carabiner"},{"id":2,"name":"rope"}]')
        res = self.api.readAll()
        self.assertEqual(2, len(res))
        self.assertEqual("carabiner", res[0].getName())
        self.assertEqual(2, res[1].getId())
        self.assertTrue(self.requests.get.call_args[0][0].endswith("/types"))
    
    def testReadAllEmptyWhenApiFails(self):
        self.requests.get.return_value = response(False)
        self.assertEqual([], self.api.readAll())
    
    def testCreateSendsJsonBody(self):
        self.requests.post.return_value = response(True)
        self.assertTrue(self.api.create(Type("helmet")))
        url, body = self.requests.post.call_args[0]
        self.assertTrue(url.endswith("/types"))
        self.assertEqual({"name": "helmet"}, json.loads(body))
    
    def testCreateEscapesQuotesAndAccents(self):
        self.requests.post.return_value = response(True)
        name = 'mousqueton "HMS" d\'été'
        self.api.create(Type(name))
        body = self.requests.post.call_args[0][1]
        self.assertEqual({"name": name}, json.loads(body))
        body.encode("ascii")  #ne doit pas lever d'exception
    
    def testCreateFalseWhenApiRefuses(self):
        self.requests.post.return_value = response(False)
        self.assertFalse(self.api.create(Type("")))
    
    def testUpdateUsesIdInUrl(self):
        self.requests.put.return_value = response(True)
        self.assertTrue(self.api.update(Type("harness", 4)))
        url, body = self.requests.put.call_args[0]
        self.assertTrue(url.endswith("/types/4"))
        self.assertEqual({"name": "harness"}, json.loads(body))
    
    def testDelete(self):
        self.requests.delete.return_value = response(True)
        self.assertTrue(self.api.delete(7))
        self.assertTrue(self.requests.delete.call_args[0][0].endswith("/types/7"))
    
    def testDeleteFalseWhenConflict(self):
        self.requests.delete.return_value = response(False)  #409 type utilisé
        self.assertFalse(self.api.delete(7))


if __name__ == '__main__':
    unittest.main()
