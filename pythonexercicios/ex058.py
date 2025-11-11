from random import randint
computador = randint(0, 10)
print('Eu sou seu computador, tente acertar um número de 0 a 10.')
acertou = False
palpite = 0
while not acertou:
    jogador = int(input('Qual o seu palpite? '))
    palpite += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais...Tente novamente')
        if jogador > computador:
            print('Menos...Tente novamente')
print('Acertou em {} tentativas!'.format(palpite))

