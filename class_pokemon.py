class Pokemon:
    def __init__(self, entry, name, types, description, it_caught):
        self.entry = entry
        self.name = name
        self.types = types
        self.description = description
        self.it_caught = it_caught
    def speak(self):
        print(f'{self.name}' * 2)
    def display_details(self):
        print(f"Entry: {self.entry}")
        print(f"Name: {self.name}")
        print(f"Types: {self.types}")
        print(f"Description: {self.description}")
        if self.it_caught == True:
            print("It was caught!")
        else:
            print("It was not caught yet.")

Pikachu = Pokemon(25, 'Pikachu', 'Electric', 'It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.', True)

Pikachu.speak()
Pikachu.display_details()

Bulbasaur = Pokemon(1, 'Bulbasaur', 'Grass and Poison', 'It has a large plant on its back. If threatened, it releases a sticky substance from its mouth.', False)
Bulbasaur.speak()
Bulbasaur.display_details()
Charmander = Pokemon(4, 'Charmander', 'Fire', 'It has a fiery tail. If threatened, it releases a stream of fire from its mouth.', False)
Charmander.speak()
Charmander.display_details()
