seg1 = float(input('Primeiro segmento: '))
seg2 = float(input('Segundo segmento: '))
seg3 = float(input('Terceiro segmento: '))
if seg1 < seg2 + seg3 and seg2 < seg1 + seg3 and seg3 < seg1 + seg2:
    print('É um triângulo ', end='')
    if seg1 == seg2 == seg3:
        print('Equilátero')
    elif seg1 != seg2 != seg3 != seg1:
        print('Escaleno')
    else:
        print('Isóceles')
else:
    print('Os segmentos acima não podem formar um triângulo!')
