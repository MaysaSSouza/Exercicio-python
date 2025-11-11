def calculo(a, b):
    mult = a * b
    print(f'A área de um terreno {a}x{b} é de {mult}m².')


print('Controle de Terrenos')
print('-'* 20)
a = float(input('LARGURA (m): '))
b = float(input('COMPRIMENTO (m): '))
calculo(a, b)

