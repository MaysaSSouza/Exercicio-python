valor = float(input('Qual é o valor da casa? R$ '))
salario = float(input('Qual p seu salário? R$'))
anos = int(input('Em quantos anos você quer pagar? '))
parcela = float(valor / anos / 12)
if parcela >= salario * 30 / 100:
    print('Seu emprestimo não foi aprovado! A parcela de R${:.2f} fica maior que 30% do seu salário.'.format(parcela))
    print('EMPRESTIMO NEGADO!')
else:
    print('O seu emprestimo foi aprovado com a prestação de R${:.2f}, durante os próximos {} anos.'.format(parcela, anos))
    print('EMPRESTIMO APROVADO!')