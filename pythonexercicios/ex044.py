prod = float(input('Qual é o valor do produto? R$'))
print('''Escolha a opção de pagamento: 
[1] À vista dinheiro ou cheque
[2] À vista cartão
[3] 2x no cartão
[4] 3x no cartão ou mais''')
opcao = int(input('Escolha uma opção: '))
if opcao == 1:
    desc = prod * (10 / 100)
    print('O valor R${} à vista tem desconto de 10% e fica R${}'.format(prod, prod - desc))
elif opcao == 2:
    desc = prod * (5 / 100)
    print('O valor R${} à vista no cartão tem desconto de 5% e fica R${}'.format(prod, prod - desc))
elif opcao == 3:
    div = prod / 2
    print('O valor R${} dividido em 2x no cartão fica com a parcela no valor de R${}'.format(prod, div))
elif opcao == 4:
    juros = prod + (prod * 20 / 100)
    totparc = int(input('São em quantas parcelas? '))
    parcela = juros / totparc
    print('O valor R${} divido em {} tem o acrescimo de 20% e fica com parcelas de R${}'.format(prod, totparc, parcela))
else:
    print('Opção inválida! Tente novamente.')


