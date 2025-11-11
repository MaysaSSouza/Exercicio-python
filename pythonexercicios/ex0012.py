p = float(input('Digite o valor do item:'))
#d = 5/100
#r = p*d
#desc = p-r
novo = p - (p*5 / 100)
print('O valor original do item é de R${:.2f} e com desconto de 5% é R${:.2f}'.format(p, novo))