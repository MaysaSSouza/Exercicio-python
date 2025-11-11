c = n = soma = 0
n = int(input('Digite um número: [999 parar]:'))
while n != 999:
    soma += n
    c += 1
    n = int(input('Digite um número: [999 parar]:'))
print('Você digitou {} valores e a soma deles é de {}'.format(c, soma))