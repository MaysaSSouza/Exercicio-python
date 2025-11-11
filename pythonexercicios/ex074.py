from random import randint
sorteio = (randint(1, 10), randint(1, 10), randint(1, 10),
        randint(1, 10), randint(1, 10))
print(f'Os numeros são: ', end='')
for n in sorteio:
    print(f'{n} ', end='')
print(f'\nO maior valor é {max(sorteio)}')
print(f'O menor valor é {min(sorteio)}')
