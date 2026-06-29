from abc import ABC, abstractmethod
import random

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

class Mage(Character):
    def deffend(self):
        pass
    def attack(self):
        pass
    def __repr__(self):
        pass

class Warrior(Character):
    def deffend(self):
        pass
    def attack(self):
        pass
    def __repr__(self):
        pass

class Archer(Character):
    def deffend(self):
        pass
    def attack(self):
        pass
    def __repr__(self):
        pass

class Battle:
    def first_start(self):
        print("Let'see whos the first!")
        while True:
            try:
                user = int(input('Enter 1 or 2: '))
                first = random.choice([1, 2])
                print(f'The judge chose: {first}')
                if user == first:
                    print('You go first!')
                    return True
                else:
                    print('The bot goes first!')
                    return False
            except ValueError:
                print('Invalid input!')
                continue
            except KeyboardInterrupt:
                print('\nBye bye!')
                exit()
    def mage(self, mage, enemy):
        self.user(enemy, mage)
    def archer(self, archer, enemy):
        self.user(enemy, archer)
    def warrior(self, warrior, enemy):
        self.user(enemy, warrior)
    def actions(self, user, bot_action, mage, enemy):
        if user == 'c' and bot_action == 'attack':
            mage.health -= enemy.level + 9
            enemy.health -= mage.level + 9
            print(f'You: {mage.health}\nBot: {enemy.health}')
        elif user == 'c' and bot_action == 'deffend':
            enemy.health -= 5
            print(f'You: {mage.health}\nBot: {enemy.health}')
        elif user == 'd' and bot_action == 'attack':
            mage.health -= 5
            print(f'You: {mage.health}\nBot: {enemy.health}')
        elif user == 'd' and bot_action == 'deffend':
            pass
            print(f'Mage: {mage.health}\nBot: {enemy.health}')
    def level_up_user(self, obj):
        print('Maximal level: 10')
        obj.level += 1
        print(f'Level up! Your current level: {obj.level}')
    def level_up_monster(self, obj):
        print('Maximal level: 10')
        obj.level += 1
        print(f"Level up! Enemy's level: {obj.level}")
    def user(self, enemy, obj):
        bot = enemy.choice_enemy()
        print(f'{obj.__class__.__name__} vs {bot}')
        print('The game has begun!')
        flag = self.first_start()
        while obj.health > 0 and enemy.health > 0:
            try:
                action = None
                if flag:
                    if obj.__class__.__name__ == 'Mage':
                        action = 'cast a spell'
                    elif obj.__class__.__name__ == 'Archer':
                        action = 'to shoot a bow'
                    elif obj.__class__.__name__ == 'Warrior':
                        action = 'shoot'
                    user =input(f'Enter an action(deffend/{action})(d/c): ').lower().strip()
                    bot_action = random.choice(['attack', 'deffend'])
                    print(f'The bot chose: {bot_action}')
                    self.actions(user, bot_action, obj, enemy)
                else:
                    bot_action = random.choice(['attack', 'deffend'])
                    print(f'The bot chose: {bot_action}')
                    user =input(f'Enter an action(deffend/{action})(d/c): ').lower().strip()
                    self.actions(user, bot_action, obj, enemy)
            except KeyboardInterrupt:
                print('Bye bye!')
                exit()
        if obj.health <= 0:
            print(f'You: 0 vs Bot:{enemy.health}')
            print('Game over!')
            self.level_up_monster(enemy)
        else:
            print(f'You: {obj.health} vs Bot: 0')
            print('You win!')
            self.level_up_user(obj)
    
    