import random

my_numbers = []
my_winning_numbers = []


for _ in range(5):
    my_numbers.append(random.randint(1, 69))
    my_winning_numbers.append(random.randint(1, 69)) #aqui lo que habia hecho era copiar y pegar el loop for, pero no es necesario, con incluir la lista my_winning_numbers, ya se puede usar el loop for para generar los números aleatorios en ambas listas.

my_numbers.append(random.randint(1, 26))
my_winning_numbers.append(random.randint(1, 26)) 
print(my_numbers)
print(my_winning_numbers) #cuidado aqui con no insertar los prints dentro del loops ya que imprime cada vez que inserta un numero en la lista, es decir, vas bvieendo cuando la lista tiene un número, luego 2...


print(my_numbers)


