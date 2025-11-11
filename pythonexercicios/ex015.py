dias = int(input('Quantos dias o carro ficou alugado?'))
km = float(input('Quantos km o carro rodou?'))
vdias = (dias * 60) + (km * 0.15)
print('O carro ficou alugado por {} dias, andou {}km e o valor do aluguel é de R${}'.format(dias, km, vdias))