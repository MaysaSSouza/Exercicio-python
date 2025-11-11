soma = maior = menor = cont = 0
barato = ''
while True:
    produto = str(input('Produto: '))
    preco = float(input('Valor: R$'))
    cont += 1
    soma += preco
    if preco > 1000:
        maior += 1
    if cont == 1 or preco < menor:
        menor = preco
        barato = produto
    resposta = ' '
    while resposta not in 'SN':
        resposta = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
    if resposta == 'N':
        break
print('-' * 20)
print('Fim do programa')
print('-' * 20)
print(f'O total do valor dos produtos é de R${soma:.2f}')
print(f'Temos {maior} produto que custa mais de R$1000.00')
print(f'O produto mais barato {barato} foi que custou R${menor:.2f}')
