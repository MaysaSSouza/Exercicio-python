from datetime import date
ano = int(input('Qual o ano de nascimento? '))
idade = date.today().year - ano
if idade <= 9:
    print('A idade de {} anos é MIRIM!'.format(idade))
elif idade <= 14:
    print('A idade de {} anos é INFANTIL!'.format(idade))
elif idade <= 19:
    print('A idade de {} anos é JUNIOR!'.format(idade))
elif idade <= 25:
    print('A idade de {} anos é de SENIOR!'.format(idade))
else:
    print('A idade de {} anos é MASTER!'.format(idade))

