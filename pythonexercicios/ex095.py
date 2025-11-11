dados = dict()
partidas = list()
time = list()
while True:
    dados.clear()
    dados['jogador'] = str(input('Nome do jogador: '))
    tot = int(input(f'Quantas partidas o {dados['jogador']} jogou? '))
    partidas.clear()
    for c in range(0, tot):
        partidas.append(int(input(f'    Quantos gols fez na {c+1} partida: ')))
    dados['gols'] = partidas[:]
    dados['total'] = sum(partidas)
    time.append(dados.copy())
    while True:
        resp = str(input('Deseja continuar? [S/N] ')).upper()[0]
        if resp in 'SN':
            break
        print('ERRO! Responda com S ou N!')
    if resp == 'N':
        break
print('-='* 30)
print('cod.', end='')
for i in dados.keys():
    print(f'{i:<15}', end='')
print()
print('-='* 30)
for k, v in enumerate(time):
    print(f'{k:>3}', end=' ')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
print('-='* 30)
while True:
    busca = int(input('Que ver os dados de qual jogador? (999 parar)'))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'Não existe jogadorcom código {busca}!')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {time[busca]['jogador']}:')
        for i, g in enumerate(time[busca]['gols']):
            print(f'No jogo {i+1} fez {g} gols.')
        print('-'* 40)
print('>>>VOLTE SEMPRE<<<')
