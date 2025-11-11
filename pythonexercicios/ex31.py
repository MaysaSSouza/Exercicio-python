viagem = float(input('Quantos km tem sua viagem? '))
if viagem <= 200:
    val1 = viagem * 0.50
    print('Sua viagem vai ter o valor de R${:.2f}.'.format(val1))
else:
    val = viagem * 0.45
    print('Sua viagem vai ter o valor de R${:.2f}.'.format(val))