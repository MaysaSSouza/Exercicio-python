import time
from random import randint
from time import sleep
print('-'* 30)
print('    NÚMEROS DA MEGA SENA    ')
print('-'* 30)
lista = list()
sorteio = list()
total = 1
resp = int(input('Quantos números você quer sortear? '))
time.sleep(1)
while total <= resp:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    sorteio.append(lista[:])
    lista.clear()
    total +=1
print(f'Sorteando {resp} jogos...')
for i, l in enumerate(sorteio):
    print(f'O {i+1} jogo: {l}')
    time.sleep(1)
print('     BOA SORTE!!!    ')
