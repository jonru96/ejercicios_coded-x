import random
def fortune():
    random.randint(1,8)
    if random.randint(1,8) == 1:
        print("Don't pursue happiness, create it.")
    elif random.randint(1,8) == 2:
        print('All things are difficult before they are easy.')
    elif random.randint(1,8) == 3:
        print('The early bird gets the worm, but the second mouse gets the cheese.')
    elif random.randint(1,8) == 4:
        print('Someone in your life needs a letter from you.')
    elif random.randint(1,8) == 5:
        print('Don`t just think. Act!')
    elif random.randint(1,8) == 6:
        print('Your heart will skip a beat.')
    elif random.randint(1,8) == 7:
        print('The fortune you search for is in another cookie.')
    else:
        print('Help! I`m being held prisoner in a Chinese bakery!')



#sin el if, elif, else
import random

options = ["Don't pursue happiness, create it.",
           "All things are difficult before they are easy.",
           "The early bird gets the worm, but the second mouse gets the cheese.",
           "Someone in your life needs a letter from you.",
           "Don't just think. Act!",
           "Your heart will skip a beat.",
           "The fortune you search for is in another cookie.",
           "Help! I'm being held prisoner in a Chinese bakery!"]

def fortune():
    random_fortune = random.randint(0, len(options) - 1)
    print(options[random_fortune]) 

fortune()
fortune()
fortune()

def fortune():
    print(random.choice(options)) #esta es otra opción que me ha dado claude: el random choice me da un elemento aleatorio de una lista









