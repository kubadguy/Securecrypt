import abc

class BaseDB(abc.ABC):
    def __init__(self, **kwargs):
        self.conn = None

    @abc.abstractmethod
    def connect(self):
        pass

    @abc.abstractmethod
    def create_tables(self):
        pass

    @abc.abstractmethod
    def insert_user(self, username, password_hash):
        pass

    @abc.abstractmethod
    def get_user(self, username):
        pass

    @abc.abstractmethod
    def close(self):
        pass
