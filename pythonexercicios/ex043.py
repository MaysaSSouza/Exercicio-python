peso = float(input('Qual é o seu peso?(kg) '))
altura = float(input('Qual é a sua altura?(m) '))
imc = peso / (altura * altura)
if imc < 18.5:
    print('Seu IMC de {:.2f}, esta abaixo do peso!'.format(imc))
elif 18.5 <= imc < 25:
    print('Seu IMC de {:.2f}, esta no peso ideal!'.format(imc))
elif 25 <= imc < 30:
    print('Seu IMC de {:.2f}, esta sobrepeso!'.format(imc))
elif 30 <= imc < 40:
    print('Seu IMC de {:.2f}, esta obesidade!'.format(imc))
else:
    print('Seu IMC de {:.2f}, é obesidade morbida!'.format(imc))
