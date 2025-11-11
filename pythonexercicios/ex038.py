n1 = int(input('Escreva um número: '))
n2 = int(input('Escreva um segundo número: '))
if n1 > n2:
    print('O primeiro valor é maior.')
elif n2 > n1:
    print('O segundo valor é maior.')
else:
    print('Os valores {} e {}, são iguais!'.format(n1, n2))
