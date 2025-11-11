palavras = ('braco', 'azul', 'verde', 'vermelho', 'amarelo', 'preto', 'roxo',
            'rosa', 'marron', 'cinza', 'chocolate', 'bege')
for le in palavras:
    print(f'\nNa palavra {le.upper()} temos: ', end='')
    for letra in le:
        if letra in 'aeiou':
            print(letra, end='')
