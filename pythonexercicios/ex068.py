from random import randint
vitoria = 0
while True:
    jogador = int(input('Escolha um número: '))
    computador = randint(0,10)
    soma = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Escolha par ou ímpar: [P/I] ')).upper().strip()[0]
    print(f'O computador pensou em {computador} e você em {jogador}. Total de {soma}', end=' ')
    print('Deu PAR' if soma % 2 == 0 else 'Deu impar')
    if tipo == 'P':
        if soma % 2 == 0:
            print('Você venceu!')
            vitoria += 1
        else:
            print('Você perdeu!')
            break
    if tipo == 'I':
        if soma % 2 == 1:
            print('Você venceu!')
            vitoria += 1
        else:
            print('Você perdeu!')
            break
    print('Vamos jogar novamente!')
print(f'GAME OVER, você venceu {vitoria} vezes.')
