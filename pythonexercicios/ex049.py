n = int(input('Digite um numero: '))
print('A tabuada do numero {} é: '.format(n))
for tab in range(1, 11):
    print('{} x {} = {}'.format(n, tab, n*tab))
print('fim')

