v = float(input('Quantos reais você tem na carteira?'))
d = v/5.45
print('Com o seu dinheiro em real de R${}, você consegue comprar US${:.3}'.format(v, d))