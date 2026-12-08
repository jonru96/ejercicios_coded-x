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
        orchp = 10          # MODIFICADO: movida aquí para que exista en todos los casos
        orcdefense = 2    # MODIFICADO: movida aquí
        orcattack = 2      # MODIFICADO: movida aquí
        if character_stats_die == 1:
            print('You rolled a 1. You have been eaten by a wild orc! Game over! 🪓')
        elif character_stats_die == 20:
            print('You rolled a 20 (crit). You were prepared for an orc attack and you killed it! You can continue your journey. 🏹')
        elif character_stats_die + investigation <= 10:
            print(f'You rolled a {character_stats_die + investigation}. You were not prepared for an orc attack. Now he starts a battle. The orc attacks first!')  
            while orchp > 0 and characterhp > 0:
                # Turno del orco (ataca primero)
                orcdice = random.randint(1, 6)                                    # MODIFICADO: dado dentro del bucle
                characterhp -= (orcattack + orcdice - characterdefense)           # MODIFICADO: turno separado
                print(f'The orc rolled a {orcdice}. Your HP is now {characterhp}.')  # MODIFICADO
                if characterhp <= 0:                                              # MODIFICADO: se comprueba antes de que el jugador responda
                    print('You have been defeated by the orc! Game over! 🪓')
                    break
                # Turno del jugador
                orchp -= (characterattack + character_attack_die - orcdefense)    # MODIFICADO: turno separado
                print(f'You rolled a {character_attack_die}. The orc\'s HP is now {orchp}.')  # MODIFICADO
                if orchp <= 0:                                                    # MODIFICADO
                    print('You have defeated the orc! You can continue your journey. 🏹')
                    break
        else:
            print(f'You rolled a {character_stats_die + investigation}. You were prepared for an orc attack and you started a battle with him. You attack first!')
            while orchp > 0 and characterhp > 0:
                # Turno del jugador (ataca primero)
                orchp -= (characterattack + character_attack_die - orcdefense)    # MODIFICADO
                print(f'You rolled a {character_attack_die}. The orc\'s HP is now {orchp}.')  # MODIFICADO
                if orchp <= 0:                                                    # MODIFICADO
                    print('You have defeated the orc! You can continue your journey. 🏹')  # MODIFICADO
                    break                                                         # MODIFICADO
                # Turno del orco
                orcdice = random.randint(1, 6)                                    # MODIFICADO
                characterhp -= (orcattack + orcdice - characterdefense)           # MODIFICADO
                print(f'The orc rolled a {orcdice}. Your HP is now {characterhp}.')  # MODIFICADO
                if characterhp <= 0:                                              # MODIFICADO
                    print('You have been defeated by the orc! Game over! 🪓')     # MODIFICADO
                    break                                                         # MODIFICADO
elif choice1 == 'run':
    print('You ran away from the sound and you are safe. As you continue walking through the forest, you find a small house with its lights on. You can either *knock* on the door or *ignore* it and keep walking.')
    choice3 = str(input('What do you want to do? '))
    if choice3 == 'knock':
        mage_hp = 20
        mage_attack = 4
        mage_defense = 2
        mage_dice = random.randint (1, 6)
        choice4 = str(input('Even before you knocked the door a man opens it and asks you to come in while saying "I knew you were coming, I have something for you". You enter the house and everything seems normal. Type *perception* to check your surroundings. '))
        if choice4 == 'perception':
            perception == character_stats_die + perception
            if perception <= 10:
                print('You notice nothing around, everything looks confortable and relaxing. You sit in a chair, and the guy offers you some food. You eat it and relax. Suddenly, you start feeling really bad')

    elif choice3 == 'ignore':
        choice4 = str(input('You ignored the house and continued walking through the forest. Suddenly, you hear a growl behind you. You turn around and see a wild wolf approaching you. You have to throw the dice: type *roll* '))
        if choice4 == 'roll':
            wolfhp = 12
            wolfdefense = 3
            wolfattack = 3
            wolfdice = random.randint(1, 6)
            if character_stats_die == 1:
                print('You rolled a 1. The wolf attacks you and you have no chance to defend yourself. Game over! 🐺')
            elif character_stats_die == 20:
                print('You rolled a 20 (crit). You were prepared for the wolf attack and you killed it! You can continue your journey. 🏹')
            elif character_stats_die + perception <= 10:
                print(f'You rolled a {character_stats_die + perception}. You were not prepared for a wolf attack. Now it starts a battle. The wolf attacks first!')
                while wolfhp > 0 and characterhp > 0:
                    # Turno del lobo (ataca primero)                                   
                    characterhp -= (wolfattack + wolfdice - characterdefense)         # MODIFICADO: turno separado
                    print(f'The wolf rolled a {wolfdice}. Your HP is now {characterhp}.')  # MODIFICADO
                    if characterhp <= 0:                                              # MODIFICADO
                        print('You have been defeated by the wolf! Game over! 🐺')
                        break
                    # Turno del jugador
                    character_attack_die = random.randint(1, 6)                       # MODIFICADO: dado dentro del bucle
                    wolfhp -= (characterattack + character_attack_die - wolfdefense)  # MODIFICADO: turno separado
                    print(f'You rolled a {character_attack_die}. The wolf\'s HP is now {wolfhp}.')  # MODIFICADO
                    if wolfhp <= 0:                                                   # MODIFICADO
                        print('You have defeated the wolf! You can continue your journey. 🏹')
                        break
            else:
                 print(f'You rolled a {character_stats_die + perception}. You were prepared for the wolf attack. Now it starts a battle. You attack first!')
                 while wolfhp > 0 and characterhp > 0:
                    wolfhp -= (character_attack_die + characterattack - wolfdefense)
                    if wolfhp <= 0:
                        print(f'You rolled a {character_attack_die}. The wolf\'s HP is now {wolfhp}.')  # MODIFICADO
                        if wolfhp <= 0:                                                   # MODIFICADO
                            print('You have defeated the wolf! You can continue your journey. 🏹')
                            break
                    if characterhp <= 0:
                        characterhp -= (wolfattack + wolfdice - characterdefense)
                        print(f'The wolf rolled a {wolfdice}. Your HP is now {characterhp}.')
                        if characterhp <= 0:
                            print('You have been defeated by the wolf! Game over! 🐺')
                            break