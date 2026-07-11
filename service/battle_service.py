import random
from utils.utils_json import write_lvl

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
    def mage(self, mage, enemy, level_list):
        self.user(enemy, mage, level_list)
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
    def find_idx(self, level_list, obj):
        for idx, el in enumerate(level_list):
            if el == obj.to_dict():
                return idx   
    def user(self, enemy, obj, level_list):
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
            if __class__.__name__ not in level_list:
                ml = {enemy.__class__.__name__:enemy.level}
                level_list.append(ml)
            else:
                obj.level = obj.level + 1
                idx = self.find_idx(level_list, obj)
                level_list[idx] = obj.__dict__
            write_lvl(level_list)
        else:
            print(f'You: {obj.health} vs Bot: 0')
            print('You win!')
            self.level_up_user(obj)
            if __class__.__name__ not in level_list:
                ml = {obj.__class__.__name__:enemy.level}
                level_list.append(ml)
            else:
                obj.level = obj.level + 1
                idx = self.find_idx(level_list, obj)
                level_list[idx] = obj.__dict__
            write_lvl(level_list)
    
    