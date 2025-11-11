cont = 0
soma = 0
for valor in range(1, 7):
    n = int(input('Digite um valor: '.format(valor)))
    if n % 2 == 0:
        cont = cont + 1
        soma = soma + n
print('Você informou {} numeros pares e a soma deles é {}'.format(cont, soma))
