from math import pi
from random import choice as ch
planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]
random_planets = ch(planets)

class Planets:
    def __init__(self, name, r):
        self.name = name
        self.r = r
    def area(self):
        area = 4 *pi * self.r ** 2
        print(f'Area of {self.name} is {area}')
        return area
        

earth = Planets('Earth', 6371)
earth.area()

#lo siguiente  le he preguntado a Claude
from math import pi

class Planet:
    def __init__(self, name, radius):
        self.name = name
        self.radius = radius  # en km

    def area(self):
        """Superficie de una esfera: 4πr²"""
        return 4 * pi * self.radius ** 2

    def __str__(self):
        return f'{self.name}: {self.area():,.0f} km²'


planets = [
    Planet('Mercury', 2439.7),
    Planet('Venus', 6051.8),
    Planet('Earth', 6371),
    Planet('Mars', 3389.5),
    Planet('Saturn', 58232),
]

for planet in planets:
    print(planet)


capitales = {'España': 'Madrid', 'Francia': 'París', 'Italia': 'Roma'}
for país, capital in capitales.items():
    print(f'{país} tiene como capital {capital}')

