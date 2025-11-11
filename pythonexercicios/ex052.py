numero = int(input('Digite um número: '))
tot = 0
for c in range(1, numero + 1):
    if numero % c == 0:
        print('', end='')
        tot += 1
    else:
        print('', end='')
print('O número {} foi divisivel {}x'.format(numero, tot))
if tot == 2:
    print('Por isso ele é primo!')
else:
    print('Por isso ele não é primo!')