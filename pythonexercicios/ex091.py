from random import randint
from time import sleep
from operator import itemgetter
sorteio = {'Jogador1': randint(0,6),
           'Jogador2': randint(0,6),
           'Jogador3:': randint(0, 6),
           'Jogador4:': randint(0, 6)}
ranking = list()
print('Valores sorteados:')
for k, v in sorteio.items():
    print(f'{k} tirou {v} nos dados.')
    sleep(1)
ranking = sorted(sorteio.items(), key=itemgetter(1), reverse=True)
print('-='* 20)
print('==RANKING DOS JOGADORES...==')
for i, v in enumerate(ranking):
    print(f'{i+1} lugar: {v[0]} com {v[1]}.')
    sleep(1)