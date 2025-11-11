from random import randint
from time import sleep
print('-=-' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-' * 20)
computador = randint(0, 5)
usu = int(input('Em que número eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if usu == computador:
    print('Parabéns, você conseguiu me vencer!')
else:
    print('Você errou! Eu pensei no número {}, eu Venci!!'.format(computador))
