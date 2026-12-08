import random

# ---------- Estadísticas del personaje ----------
characterhp = 15
characterdefense = 2
characterattack = 3
perception = 1
investigation = 3

choice1 = input('You are in the middle of a forest during the night, alone, and a sound reaches your ear: do you *investigate* the sound or do you *run*? ')

# =====================================================
# CAMINO 1: INVESTIGAR (orco)
# =====================================================
if choice1 == 'investigate':
    choice2 = input('As you approach the sound, something moves inside the bushes. You have to throw the dice: type *roll* ')

    if choice2 == 'roll':
        orchp = 10
        orcdefense = 2
        orcattack = 2
        dado = random.randint(1, 20)

        if dado == 1:
            print('You rolled a 1. You have been eaten by a wild orc! Game over! 🪓')

        elif dado == 20:
            print('You rolled a 20 (crit). You were prepared for an orc attack and you killed it! You can continue your journey. 🏹')

        elif dado + investigation <= 10:
            print(f'You rolled a {dado + investigation}. You were not prepared for an orc attack. The orc attacks first!')
            while orchp > 0 and characterhp > 0:
                # Turno del orco
                orcdice = random.randint(1, 6)
                danio = orcattack + orcdice - characterdefense
                characterhp = characterhp - danio
                print(f'The orc rolled a {orcdice} and dealt {danio}. Your HP is now {characterhp}.')
                # Turno del jugador (solo si sigue vivo)
                if characterhp > 0:
                    attackdice = random.randint(1, 6)
                    danio = characterattack + attackdice - orcdefense
                    orchp = orchp - danio
                    print(f'You rolled a {attackdice} and dealt {danio}. The orc\'s HP is now {orchp}.')
            if characterhp <= 0:
                print('You have been defeated by the orc! Game over! 🪓')
            else:
                print('You have defeated the orc! You can continue your journey. 🏹')

        else:
            print(f'You rolled a {dado + investigation}. You were prepared for an orc attack. You attack first!')
            while orchp > 0 and characterhp > 0:
                # Turno del jugador
                attackdice = random.randint(1, 6)
                danio = characterattack + attackdice - orcdefense
                orchp = orchp - danio
                print(f'You rolled a {attackdice} and dealt {danio}. The orc\'s HP is now {orchp}.')
                # Turno del orco (solo si sigue vivo)
                if orchp > 0:
                    orcdice = random.randint(1, 6)
                    danio = orcattack + orcdice - characterdefense
                    characterhp = characterhp - danio
                    print(f'The orc rolled a {orcdice} and dealt {danio}. Your HP is now {characterhp}.')
            if characterhp <= 0:
                print('You have been defeated by the orc! Game over! 🪓')
            else:
                print('You have defeated the orc! You can continue your journey. 🏹')

    else:
        print('You hesitated too long and the moment passed...')

# =====================================================
# CAMINO 2: HUIR
# =====================================================
elif choice1 == 'run':
    print('You ran away from the sound and you are safe. As you continue walking through the forest, you find a small house with its lights on. You can either *knock* on the door or *ignore* it and keep walking.')
    choice3 = input('What do you want to do? ')

    # ---------- Llamar a la puerta (mago) ----------
    if choice3 == 'knock':
        mage_hp = 20
        mage_attack = 4
        mage_defense = 2

        print('Even before you knocked, a man opens the door and says "I knew you were coming, I have something for you". You enter the house and everything seems normal.')
        choice4 = input('Type *perception* to check your surroundings: ')

        if choice4 == 'perception':
            dado = random.randint(1, 20)
            total = dado + perception
            mago_ataca_primero = False
            hay_combate = True

            if dado == 1:
                print('You rolled a 1. You were so distracted that the man approaches you from behind and kills you. He is a mage seeking new souls and now you are part of his army. Game over! 🪓')
                hay_combate = False

            elif dado == 20:
                print('You rolled a 20 (crit). You realize the house and the man are not what they seem. You turn around and attack first!')

            elif total <= 10:
                print(f'You rolled a {total}. You notice nothing strange. You sit down and the man offers you some food. You eat it and relax.')
                print('Suddenly, you start feeling really bad. The man is a powerful mage seeking new souls and he attacks you!')
                mago_ataca_primero = True
                choice5 = ''
                while choice5 != 'combat':
                    choice5 = input('Type *combat* ')

            else:
                print(f'You rolled a {total}. You notice the man is a famous and dangerous mage. You start the combat!')
                choice5 = ''
                while choice5 != 'combat':
                    choice5 = input('Type *combat* ')

            # ----- Combate contra el mago -----
            if hay_combate:
                if mago_ataca_primero:
                    # El mago ataca primero
                    while mage_hp > 0 and characterhp > 0:
                        magedice = random.randint(1, 6)
                        danio = mage_attack + magedice - characterdefense
                        characterhp = characterhp - danio
                        print(f'The mage rolled a {magedice} and dealt {danio}. Your HP is now {characterhp}.')
                        if characterhp > 0:
                            attackdice = random.randint(1, 6)
                            danio = characterattack + attackdice - mage_defense
                            mage_hp = mage_hp - danio
                            print(f'You rolled a {attackdice} and dealt {danio}. The mage\'s HP is now {mage_hp}.')
                else:
                    # El jugador ataca primero
                    while mage_hp > 0 and characterhp > 0:
                        attackdice = random.randint(1, 6)
                        danio = characterattack + attackdice - mage_defense
                        mage_hp = mage_hp - danio
                        print(f'You rolled a {attackdice} and dealt {danio}. The mage\'s HP is now {mage_hp}.')
                        if mage_hp > 0:
                            magedice = random.randint(1, 6)
                            danio = mage_attack + magedice - characterdefense
                            characterhp = characterhp - danio
                            print(f'The mage rolled a {magedice} and dealt {danio}. Your HP is now {characterhp}.')

                if characterhp <= 0:
                    print('You died and now you are part of the mage army. Game over! 🪓')
                else:
                    print('You defeated the mage and completed this adventure! 🏹')

        else:
            print('You hesitated and the man smiles... Game over.')

    # ---------- Ignorar la casa (lobo) ----------
    elif choice3 == 'ignore':
        choice4 = input('You ignored the house and continued walking through the forest. Suddenly, you hear a growl behind you. You turn around and see a wild wolf approaching you. You have to throw the dice: type *roll* ')

        if choice4 == 'roll':
            wolfhp = 12
            wolfdefense = 3
            wolfattack = 3
            dado = random.randint(1, 20)

            if dado == 1:
                print('You rolled a 1. The wolf attacks you and you have no chance to defend yourself. Game over! 🐺')

            elif dado == 20:
                print('You rolled a 20 (crit). You were prepared for the wolf attack and you killed it! You can continue your journey. 🏹')

            elif dado + perception <= 10:
                print(f'You rolled a {dado + perception}. You were not prepared for a wolf attack. The wolf attacks first!')
                while wolfhp > 0 and characterhp > 0:
                    # Turno del lobo
                    wolfdice = random.randint(1, 6)
                    danio = wolfattack + wolfdice - characterdefense
                    characterhp = characterhp - danio
                    print(f'The wolf rolled a {wolfdice} and dealt {danio}. Your HP is now {characterhp}.')
                    # Turno del jugador (solo si sigue vivo)
                    if characterhp > 0:
                        attackdice = random.randint(1, 6)
                        danio = characterattack + attackdice - wolfdefense
                        wolfhp = wolfhp - danio
                        print(f'You rolled a {attackdice} and dealt {danio}. The wolf\'s HP is now {wolfhp}.')
                if characterhp <= 0:
                    print('You have been defeated by the wolf! Game over! 🐺')
                else:
                    print('You have defeated the wolf! You can continue your journey. 🏹')

            else:
                print(f'You rolled a {dado + perception}. You were prepared for the wolf attack. You attack first!')
                while wolfhp > 0 and characterhp > 0:
                    # Turno del jugador
                    attackdice = random.randint(1, 6)
                    danio = characterattack + attackdice - wolfdefense
                    wolfhp = wolfhp - danio
                    print(f'You rolled a {attackdice} and dealt {danio}. The wolf\'s HP is now {wolfhp}.')
                    # Turno del lobo (solo si sigue vivo)
                    if wolfhp > 0:
                        wolfdice = random.randint(1, 6)
                        danio = wolfattack + wolfdice - characterdefense
                        characterhp = characterhp - danio
                        print(f'The wolf rolled a {wolfdice} and dealt {danio}. Your HP is now {characterhp}.')
                if characterhp <= 0:
                    print('You have been defeated by the wolf! Game over! 🐺')
                else:
                    print('You have defeated the wolf! You can continue your journey. 🏹')

        else:
            print('You hesitated and the wolf jumps on you. Game over! 🐺')

    else:
        print('You stood still, unable to decide, and the night swallowed you...')

else:
    print('You stood still, unable to decide, and the night swallowed you...')
