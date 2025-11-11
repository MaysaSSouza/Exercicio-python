listagem = ('Banana', 1.50, 'Laranja', 2.70, 'Maçã', 3.40,
            'Uva', 4.99, 'Pêra', 3.80, 'Melancia', 1.99,
            'Amora', 1.50, 'Abacaxi', 6.30)
print('-' *40)
print(f'{"Listagem de Preços":^40}')
print('-' *40)
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<30}', end='')
    else:
        print(f'R${listagem[pos]:>7.2f}')
print('-' *40)
