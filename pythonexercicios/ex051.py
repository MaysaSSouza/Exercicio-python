termo = int(input('Primeiro termo: '))
razao = int(input('Digite a razão: '))
decimo = termo + (10 - 1) * razao
for num in range (termo, decimo + razao, razao):
    print('{}'.format(num), end = ' ➝ ')
print('Acabou')
