from math import sin, cos, tan, radians
angulo = float(input('Digite o ângulo:'))
seno = sin(radians(angulo))
print('O ângulo de {} tem seno de {:.2f}'.format(angulo, seno))
coseno = cos(radians(angulo))
print('O ângulo de {} tem o coseno de {:.2f}'.format(angulo, coseno))
tangente = tan(radians(angulo))
print('O ângulo de {} tem o tangente de {:.2f}'.format(angulo,tangente))