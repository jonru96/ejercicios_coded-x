import random
symbols = ('🍒','🍇', '🍉', '7️⃣')
results = random.choices(symbols, k = 3)

print(f'{results[0]}  | {results[1]}  | {results[2]}|')
if results[0] == '7️⃣' and results[1] == '7️⃣' and results[2] == '7️⃣':
    print('Jackpot')
else:
    print('Thanks for playing')

def play():
    while True:
        results = random.choices(symbols, k=3)
        print(f'{results[0]}  | {results[1]}  | {results[2]}  |')

        if results == ['7️⃣', '7️⃣', '7️⃣']:
            print('Jackpot')
            break

        # Pregunta hasta recibir 'y' o 'n'
        while True:
            answer = input('Do you want to play again? (Y/N): ').lower()
            if answer in ('y', 'n'):
                break
            print('Please type Y or N.')

        if answer == 'n':
            print('Thanks for playing')
            break

play()

