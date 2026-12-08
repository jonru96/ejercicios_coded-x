import random
characterhp = 15
characterdefense = 2
characterattack = 3
perception = 1
charisma = 2
investigation = 3
character_attack_die = random.randint(1, 6)
character_stats_die = random.randint(1, 20)

choice1 = str(input('You are in the middle of a forest during the night, alone, and a sound reaches your ear: do you *investigate* the sound or do you *run*? '))
if choice1 == 'investigate':
    choice2 = str(input('As you approach the sound, something moves inside the bushes. You have to throw the dice: type *roll* '))
    if choice2 == 'roll':
        if character_stats_die == 1:
            print('You rolled a 1. You have been eaten by a wild orc! Game over! 🪓')
        elif character_stats_die == 20:
            print('You rolled a 20 (crit). You were prepared for the orc attack and you killed it! You can continue your journey. 🏹')
        elif character_stats_die + investigation <= 10:
            print(f'You rolled a {character_stats_die + investigation}. You were not prepared for an orc attack. Now he starts a battle.')
            orchp = 6
            orcdefense = 1
            orcattack = 2
            orcdice = random.randint(1, 6) #los dados de los enemigos deben ir con el nombre del enemigo y y "dice"
            while orchp > 0 and characterhp > 0:
                characterhp -= (orcattack + orcdice - characterdefense)
                orchp -= (characterattack + character_attack_die - orcdefense)
                print(f'You rolled a {character_attack_die} and the orc rolled a {orcdice}. Your HP is now {characterhp} and the orc\'s HP is now {orchp}.')
                if characterhp <= 0:
                    print('You have been defeated by the orc! Game over! 🪓')
                    break
                elif orchp <= 0:
                    print('You have defeated the orc! You can continue your journey. 🏹')
                    break
        else:
            print(f'You rolled a {character_stats_die + investigation}. You were prepared for an orc attack and you started a battle with him.')
            while orchp > 0 and characterhp > 0:
elif choice1 == 'run':
    print('You ran away from the sound and you are safe. As you continue walking through the forest, you find a small house with its lights on. You can either *knock* on the door or *ignore* it and keep walking.')
    choice3 = str(input('What do you want to do? '))
    if choice3 == 'knock':
        choice4 = str(input('Even before you knocked the door a man opens it and asks you to come in while saying "I knew you were coming, I have something for you". You enter the house and everything seems normal. Type *perception* to check your surroundings. '))
    elif choice3 == 'ignore':
        choice4 = str(input('You ignored the house and continued walking through the forest. Suddenly, you hear a growl behind you. You turn around and see a wild wolf approaching you. You have to throw the dice: type *roll* '))
        if choice4 == 'roll':
            die_ignore = random.randint(1, 12)
            if die_ignore == 1:
                print('You rolled a 1. The wolf attacks you and you have no chance to defend yourself. Game over! 🐺')
            elif die_ignore == 12:
                print('You rolled a 12 (crit). You were prepared for the wolf attack and you killed it! You can continue your journey. 🏹')
            else:
                print(f'You rolled a {die_ignore}. You were not prepared for a wolf attack. Now it starts a battle.')
                wolfhp = 8
                wolfdefense = 1
                wolfattack = 3
                wolfdice = random.randint(1, 6)
                while wolfhp > 0 and characterhp > 0:
                    characterhp -= (wolfattack + wolfdice - characterdefense)
                    wolfhp -= (characterattack + character_attack_die - wolfdefense)
                    print(f'You rolled a {character_attack_die} and the wolf rolled a {wolfdice}. Your HP is now {characterhp} and the wolf\'s HP is now {wolfhp}.')
                    if characterhp <= 0:
                        print('You have been defeated by the wolf! Game over! 🐺')
                        break
                    elif wolfhp <= 0:
                        print('You have defeated the wolf! You can continue your journey. 🏹')
                        break