numeros = [[], []]
valor = 0
for v in range(1, 8):
    valor = (int(input(f'Digite o{v} valor: ')))
    if valor % 2 == 0:
        numeros[0].append(valor)
    else:
        numeros[1].append(valor)
print('-'* 20)
print(f'Numeros par: {sorted(numeros[0])}')
print(f'Numeros impar: {sorted(numeros[1])}')
