time = ('Corinthias', 'Atletico MG', 'Palmeiras', 'Flamengo', 'Vasco',
        'Chapecoense', 'São Paulo', 'Gremio', 'Juventude', 'Santos',
        'Botafogo', 'Fluminense', 'Bahia')
print(f'Os 5 primeiros colocados são {time[:5]}')
print('---' *20)
print(f'Os 4 ultimos colocados são: {time[-4:]}')
print('---' *20)
print(f'Os times em ordem alfabetica é {sorted(time)}')
print('---' *20)
print(f'A Chapecoense esta na {time.index('Chapecoense')+1} posição ')
print('---' *20)
