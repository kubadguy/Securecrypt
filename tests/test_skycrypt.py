import unittest
from securecrypt.engines.skycrypt import SkyCrypt

class TestSkyCrypt(unittest.TestCase):
    def setUp(self):
        self.engine = SkyCrypt(rounds=12)

    def test_hash_and_compare(self):
        pw = "mySecret123"
        hashed = self.engine.crypt(pw)
        self.assertTrue(self.engine.compare(pw, hashed))
        self.assertFalse(self.engine.compare("wrongPassword", hashed))

    def test_generate_salt(self):
        salt = self.engine.generate_salt()
        self.assertIsInstance(salt, str)
        self.assertTrue(len(salt) > 0)

if __name__ == "__main__":
    unittest.main()
