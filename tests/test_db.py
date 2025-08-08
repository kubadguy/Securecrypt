import unittest
from securecrypt.database.memory_db import MemoryDB

class TestMemoryDB(unittest.TestCase):
    def setUp(self):
        self.db = MemoryDB()

    def test_insert_and_get_user(self):
        self.db.insert_user("alice", "hashed_pass")
        user = self.db.get_user("alice")
        self.assertIsNotNone(user)
        self.assertEqual(user["password_hash"], "hashed_pass")

    def test_get_nonexistent_user(self):
        user = self.db.get_user("ghost")
        self.assertIsNone(user)

if __name__ == "__main__":
    unittest.main()
