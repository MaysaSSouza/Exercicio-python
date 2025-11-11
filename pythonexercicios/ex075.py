valor = (int(input('Digite o primeiro valor: ')), int(input('Digite o segundo valor: '))
          , int(input('Digite o terceiro valor: ')), int(input('Digite o quarto valor: ')))
print(f'Você digitou os valores {valor}')
print(f'O valor 9 apareceu {valor.count(9)}x')
if 3 in valor:
    print(f'O valor 3 apareceu pela primeira vez na {valor.index(3)+1} posição')
else:
    print('O valor 3 não foi digitado em nenhuma posição')
print(f'Os valores pares foram: ', end='')
for n in valor:
    if n % 2 == 0:
        print(n, end='')

