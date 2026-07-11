from service.battle_service import Battle
from members.enemy import Enemy
from utils.utils_json import open_lvl
from members.archer import Archer
from members.mage import Mage
from members.warrior import Warrior

def main():
    level_list = open_lvl()
    enemy = Enemy()
    battle = Battle()
    print('IMPOERTAN: If you want to exit the game enter(ctrlC)!')
    print(f'1)Mage\n2)Archer\n3)Warrior')
    while True:
        try:
            choice = int(input('Select a character by the variant: '))
            if choice == 1:
                if level_list == []:
                    mage = Mage()
                else:
                    mage = Mage(level_list[mage.__class__.__name__])
                battle.mage(mage, enemy, level_list)
            elif choice == 2:
                if level_list == []:
                    archer = Archer()
                else:
                    archer = Archer(level_list[archer.__class__.__name__])
                battle.archer(archer, enemy)
            elif choice == 3:
                if level_list == []:
                    warrior = Warrior()
                else:
                    warrior = Warrior(level_list[warrior.__class__.__name__])
                battle.warrior(warrior, enemy)
            else:
                print('Invalid input!')
                continue
        except ValueError:
            print('Invalid input!')
            continue
        except KeyboardInterrupt:
            print('Bye bye!')
            break
main()