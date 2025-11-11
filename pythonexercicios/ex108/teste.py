from ex108 import moeda

p = float(input('Digite o preço R$ '))
print(f'A metade de {moeda.moeda(p)} é {moeda.moeda(moeda.metade(p))}')
print(f'O dobro de {moeda.moeda(p)} é {moeda.moeda(moeda.dobro(p))}')

print(f'Aumentando em 10%, temos {moeda.moeda(moeda.aumenta(p, 10))}')
print(f'Reduzindo em 30%, temos {moeda.moeda(moeda.diminuir(p, 30))}')