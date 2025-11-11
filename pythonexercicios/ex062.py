print('Gerador de PA')
print('-=-' * 10)
primeiro = int(input('Digite o termo: '))
razao = int(input('Digite a razão: '))
termo = primeiro
c = 1
total = 0
mais = 10
while mais != 0:
    total = total + mais
    while c <= total:
        print('{}'.format(termo), end = ' ➝ ')
        termo += razao
        c += 1
    print('Pausa')
    mais = int(input('Quantos termos quer mostra a mais? '))
print('Progressão finalizada com {} termos mostrados.'.format(total))
print('Fim')