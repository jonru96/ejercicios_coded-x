a = [1, 2, 3]
b = [10, 20, 30]
sumas = list(map(lambda x, y: x + y, a, b))
print(sumas)  # [11, 22, 33]

resultado = map(lambda x: x ** 2, range(1_000_000))
print(next(resultado))  # 0  (solo calcula un elemento)
print(next(resultado))

names = ['Anthony', 'Benedict', 'Colin', 'Daphne', 'Eloise']

filtered_names = list(filter(lambda name: name[0].upper() != 'A', names))

print(filtered_names)   # Output: ['Benedict', 'Colin', 'Daphne', 'Eloise']