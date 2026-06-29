from classes import Enemy, Mage, Archer, Warrior, Battle

def main():
    enemy = Enemy()
    battle = Battle()
    print('IMPOERTAN: If you want to exit the game enter(ctrlC)!')
    print(f'1)Mage\n2)Archer\n3)Warrior')
    while True:
        try:
            choice = int(input('Select a character by the variant: '))
            if choice == 1:
                mage = Mage()
                battle.mage(mage, enemy)
            elif choice == 2:
                archer = Archer()
                battle.archer(archer, enemy)
            elif choice == 3:
                warrior = Warrior()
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

#-health