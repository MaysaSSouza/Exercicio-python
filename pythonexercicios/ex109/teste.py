from ex109 import moeda

p = float(input('Digite o preço R$ '))
print(f'A metade de {moeda.moeda(p)} é {moeda.metade(p, True)}')
print(f'O dobro de {moeda.moeda(p)} é {moeda.dobro(p, True)}')

print(f'Aumentando em 10%, temos {moeda.aumenta(p, 10, True)}')
print(f'Reduzindo em 30%, temos {moeda.diminuir(p, 30, True)}')