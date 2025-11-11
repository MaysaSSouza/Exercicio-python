valor = []
maior = menor = 0
for c in range(0, 5):
    valor.append(int(input(f'Digite um valor na posição {c}:')))
    if c == 0:
        maior = menor = valor[c]
    else:
        if valor[c] > maior:
            maior = valor[c]
        if valor[c] < menor:
            menor = valor[c]
print('-' * 20)
print(f'{valor}')
print(f'O maior valor é: {max(valor)} nas posições: ', end='')
for i, v in enumerate(valor):
    if v == maior:
        print(f'{i}...', end='')
print()
print(f'O menor valor é: {min(valor)} nas posições: ', end='')
for i, v in enumerate(valor):
    if v == menor:
        print(f'{i}...', end='')
print()
