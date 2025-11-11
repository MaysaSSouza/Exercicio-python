somaidade = 0
media = 0
maioridade = 0
nomevelho = ''
totmulher20 = 0
for p in range(1, 5):
    print('-----{} Pessoa -------'.format(p))
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).strip()
    somaidade += idade
    if p == 1 and sexo in 'Mm':
        maioridade = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridade:
        maioridade = idade
        nomevelho = nome
    if sexo in 'Fm' and idade < 20:
        totmulher20 += 1
media = somaidade / 4
print('A media de idade é {}.'.format(media))
print('O homem mais velho tem {} anos e o nome dele é {}'.format(maioridade, nomevelho))
print('O total de {} mulheres com menos de 20 anos.'.format(totmulher20))
