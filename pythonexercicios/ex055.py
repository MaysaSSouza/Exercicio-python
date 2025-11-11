pesomaior = 0
pesomenor = 0
for p in range(1, 6):
    peso = float(input('Qual o {} peso? '.format(p)))
    if p == 1:
        pesomaior = peso
        pesomenor = peso
    else:
        if peso > pesomaior:
            pesomaior = peso
        if peso < pesomenor:
            pesomenor = peso
print('O maior peso lido é {}kg'.format(pesomaior))
print('O menor peso lido é {}kg'.format(pesomenor))
