numeros = ('zero', 'um', 'dois', 'tres', 'quatro', 'cinco',
           'seis', 'sete', 'oito', 'nove', 'dez')
while True:
    escolha = int(input('Digite um numero de 0 a 10: '))
    if  0 <= escolha <= 10:
        break
    print('Tente novamente. ', end='')
print(f'Você digitou o numero {numeros[escolha]}')

