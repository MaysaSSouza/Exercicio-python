vel = float(input('Qual é a velocidade do carro? '))
print('A velocidade do carro é de {}km.'.format(vel))
mul = (vel - 80) * 7
if vel > 80:
    print('Você foi multado em R${:.2f}!'.format(mul))
else:
    print('Siga em frente!')

