from datetime import date
ano = int(input('Qual o ano de nascimento? '))
idade = date.today().year - ano
if idade == 18:
    print('Você tem {} anos e precisa se alistar!'.format(idade))
elif idade < 18:
    id = 18 - idade
    print('Você tem {} anos e falta {} anos para se alistar!'.format(idade, id))
else:
    id1 = idade - 18
    print('Você já tem {} anos e deveria ter se alistado a {} anos atras!'.format(idade, id1))

