cont = soma = 0
while True:
    numero = int(input('Digite um numero: [999 Parar]'))
    if numero == 999:
        break
    cont += 1
    soma += numero
print(f'Você digitou {cont} numeros e a soma deles é {soma}.')

