import unittest
from core import flatten_dict, json_to_ini

class TestBridge(unittest.TestCase):
    def test_flatten_and_ini(self):
        d = {"db": {"host": "localhost", "port": 5432}}
        self.assertEqual(flatten_dict(d)["DB_PORT"], 5432)
        self.assertIn("[db]", json_to_ini(d))

if __name__ == "__main__":
    unittest.main()
