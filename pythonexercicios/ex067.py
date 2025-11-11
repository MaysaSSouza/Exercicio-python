while True:
    numero = int(input('Você quer a tabuada de qual número?'))
    print('-' *20)
    if numero < 0:
        break
    for num in range(1, 10):
        print(f'{numero} x {num} = {numero * num}')
print('Programa de tabuada encerrado!')
