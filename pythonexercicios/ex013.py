s = float(input('Qual o seu salário?'))
p = s+ (s*15/100)
print('Seu salario de R${:.2f}, tera um aumento de 15% e ficara no valor de R${:.2f}'.format(s, p))