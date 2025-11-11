'''opo = float(input('Comprimento do cateto oposto:'))
adj = float(input('Comprimento do adjacente:'))
hi = (opo ** 2 + adj ** 2) ** (1/2)
print('A hipotenusa vai medir {:.2f}'.format(hi))'''

import math
opo = float(input('Comprimento do cateto oposto:'))
adj = float(input('Comprimento do adjacente:'))
hi = math.hypot(opo, adj)
print('A hipotenusa vai medir {:.2f}'.format(hi))