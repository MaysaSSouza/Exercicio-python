import time
from random import randint
from time import sleep
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0, 2)
print('=-' * 20)
print('Vamos jogar JOKENPO!!')
print('=-' * 20)
print('''Escolha uma opção abaixo:
 [0] Pedra
 [1] Papel
 [2] Tesoura ''')
play1 = int(input('Qual é a sua escolha? '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO')
sleep(1)
print('-=' * 15)
print('O computador jogou {}.'.format(itens[computador]))
print('Você jogou {}.'.format(itens[play1]))
print('-=' * 15)
if computador == 0:
    if play1 == 0:
        print('Empatou!')
    elif play1 == 1:
        print('Você VENCEU!')
    elif play1 == 2:
        print('Você PERDEU!')
    else:
        print('Opção inválida!')
elif computador == 1:
    if play1 == 1:
        print('Empatou!')
    elif play1 == 0:
        print('Você VENCEU!')
    elif play1 == 2:
        print('você VENCEU!')
    else:
        print('Opção inválida!')
elif computador == 2:
    if play1 == 2:
        print('Empatou!')
    elif play1 == 0:
        print('Você VENCEU!')
    elif play1 == 1:
        print('Você PERDEU!')
    else:
        print('Opção inválida!')
