from abc import ABC, abstractmethod

class UserRegisterIterface(ABC):

    @abstractmethod
    def register_user(self, username: str, password: str) -> dict: pass