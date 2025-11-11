cont1 = cont2 = cont3 = 0
while True:
    idade = int(input('Digite a idade: '))
    if idade >= 18:
        cont1 += 1
    tipose = ' '
    while tipose not in 'FM':
        tipose = str(input('Sexo: [F/M]:')).upper().strip()[0]
        if tipose == 'M':
            cont2 += 1
        elif tipose == 'F' and idade < 20:
            cont3 += 1
    resp = ' '
    while resp not in 'SN':
        print('-' * 20)
        resp = str(input('Quer continuar? [S/N]:')).upper().strip()[0]
        print('-' * 20)
    if resp == 'N':
        break
print(f'A quantidade de pessoas maiores de 18 são {cont1}.')
print(f'A quantidade de homens é de {cont2}.')
print(f'A quantidade de mulheres menores de 20 anos é {cont3}.')
