import os
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from server import Handler

class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
    def test_health_and_requests(self):
        for path in ("/healthz", "/readyz", "/"):
            with urlopen(self.url + path) as response:
                self.assertEqual(response.status, 200)
        with patch.dict(os.environ, {"DEMO_FAIL": "1"}):
            with self.assertRaises(HTTPError) as err:
                urlopen(self.url + "/")
            self.assertEqual(err.exception.code, 503)
        with urlopen(self.url + "/metrics") as response:
            self.assertIn('demo_requests_total{status="503"}', response.read().decode())

if __name__ == "__main__":
    unittest.main()
