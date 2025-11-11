dados = dict()
partidas = list()
dados['jogador'] = str(input('Nome do jogador: '))
tot = int(input(f'Quantas partidas o {dados['jogador']} jogou? '))
for c in range(0, tot):
    partidas.append(int(input(f'    Quantos gols fez na {c+1} partida: ')))
dados['gols'] = partidas[:]
dados['total'] = sum(partidas)
print('-='* 30)
print(dados)
print('-='* 30)
for k, v in dados.items():
    print(f'O campo {k} tem o valor {v}.')
print('-='* 30)
print(f'O jogador {dados['jogador']} jogou {len(dados['jogador'])} partidas.')
for i, v in enumerate(dados['gols']):
    print(f'    => Na partida {i+1} fez {v} fez gols.')
print(f'Foi um total de {dados['total']} gols.')