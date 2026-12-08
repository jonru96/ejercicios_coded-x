menu = ['Cheeseburger', 'fries', 'soda', 'ice cream', 'cookie']
def get_item(i):
    if i == 1:
        return menu[0]
    elif i == 2:
        return menu[1]
    elif i == 3:
        return menu[2]
    elif i == 4:
        return menu[3]
    else:
        return menu[4]

def welcome_menu():
    print("Welcome to the Burger Menu")
    print("1. Cheeseburger")
    print("2. Fries")
    print("3. Soda")
    print("4. Ice Cream")
    print("5. Cookie")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    print(choice)
    if choice == 6:
        print("Exiting the menu")
    else:
        item = get_item(choice)
        print("You selected: " + item)

welcome_menu()




