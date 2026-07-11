from abc import ABC, abstractmethod

class Character(ABC):
    def __init__(self, level=1, health=100):
        self.level = level
        self.health = health
    @abstractmethod
    def deffend(self):
        pass
    @abstractmethod
    def attack(self):
        pass
    @abstractmethod
    def __repr__(self):
        return f'Level: {self.level}\nHealth: {self.health}'