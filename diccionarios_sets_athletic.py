
'''Create a list of dictionaries where each dictionary represents a player. Include attributes such as 'name,' 'position,' and 'jersey number.'
Print out a list of all player positions in the dataset.
Choose a player and update their game statistics in the dataset.
Calculate the average statistics (e.g., yards gained, touchdowns) for all players and print the results
Yo utilizare al Athletic en la final de Copa'''

diccionario_portero = {'nombre': 'Unai Simón', 'posición': 'portero', 'número': '1', 'goles': 0}
diccionario_defensa1 = {'nombre': 'Yeray', 'posición': 'def. central', 'número': '5', 'goles': 0}
diccionario_defensa2 = {'nombre': 'Yuri Berbiche', 'posición': 'def. central', 'número': '17', 'goles': 0}
diccionario_defensa3 = {'nombre': 'De Marcos', 'posición': 'LD', 'número': '18', 'goles': 0}
diccionario_defensa4 = {'nombre': 'Núñez', 'posición': 'LI', 'número': '14', 'goles': 0}
diccionario_medio1 = {'nombre': 'Vesga', 'posición': 'MC', 'número': '6', 'goles': 0}
diccionario_medio2 = {'nombre': 'Sancet', 'posición': 'MC', 'número': '8', 'goles': 0}
diccionario_medio3 = {'nombre': 'Ruiz de Galarreta', 'posición': 'MC', 'número': '16', 'goles': 1}
diccionario_medio4 = {'nombre': 'Berenguer', 'posición': 'DC', 'número': '7', 'goles': 0}
diccionario_delantero1 = {'nombre': 'Nico', 'posición': 'EI', 'número': '10', 'goles': 3}
diccionario_delantero2 = {'nombre': 'Iñaki', 'posición': 'ED', 'número': '11', 'goles': 2}

jugadores = [diccionario_portero, diccionario_defensa1, diccionario_defensa2, diccionario_defensa3, diccionario_defensa4, diccionario_medio1, diccionario_medio2, diccionario_medio3, diccionario_medio4, diccionario_delantero1, diccionario_delantero2]
diccionario_delantero1.update({'número': '12'})
print(diccionario_delantero1)
print(jugadores[0])           # ¿qué te devuelve?
print(jugadores[0]['nombre']) # ¿y ahora?
def goles_jugadores(jugadores):
    all_goles = 0
    for i in jugadores:
        all_goles += i['goles']
    media_goles = all_goles / len(jugadores)
    print(media_goles, all_goles)
    return  all_goles, media_goles



total, media = goles_jugadores(jugadores)
print(total)
print(media)
    


