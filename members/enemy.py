from members.character import Character
import random

class Enemy(Character):
    def deffend(self):
        pass
    def attack(self):
        pass
    def choice_enemy(self):
        enemy = random.choice(['Monster', 'Enemy'])
        return enemy
    def __repr__(self):
        pass