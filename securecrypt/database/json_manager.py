import json
import os
from ..config import DATABASE_PATH

class JSONManager:
    def __init__(self, file_name="secure_data.json"):
        self.file_path = os.path.join(DATABASE_PATH, file_name)
        os.makedirs(DATABASE_PATH, exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)

    def _load(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def set(self, key, value):
        data = self._load()
        data[key] = value
        self._save(data)

    def get(self, key):
        data = self._load()
        return data.get(key)

    def delete(self, key):
        data = self._load()
        if key in data:
            del data[key]
            self._save(data)

    def list_all(self):
        return list(self._load().items())
