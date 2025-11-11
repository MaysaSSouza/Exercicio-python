cont = soma = media = menor = maior = 0
continuar = 'S'
while continuar in ('Ss'):
    valor = int(input('Digite um valor: '))
    soma += valor
    cont += 1
    if cont == 1:
        maior = menor = valor
    else:
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor
    continuar = str(input('Quer continuar? [S/N]')).upper().strip()[0]
media = soma / cont
print('Você digitou {} números e a média deles é {}'.format(cont, media))
print('O maior número é {} e o menor é {}.'.format(maior, menor))
