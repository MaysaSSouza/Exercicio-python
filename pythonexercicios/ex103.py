def ficha(nome='<desconhecido>', gol=0):
    print(f'O jogador {nome}, fez {gol} gol(s) no campeonato.')


nome = str(input('Nome do Jogador: '))
gol = str(input('Quantos gol(s) fez no campeonato: '))
if gol.isnumeric():
    gol = int(gol)
else:
    gol = 0
if nome.strip() == '':
    ficha(gol=gol)
else:
    ficha(nome, gol)
