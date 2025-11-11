lista = []
listapar = []
listaimpar = []
while True:
    lista.append(int(input('Digite um valor: ')))
    resposta = str(input('Deseja continuar? [S/N]')).upper().strip()[0]
    if resposta in 'Nn':
        break
for i, v in enumerate(lista):
    if v % 2 == 0:
        listapar.append(v)
    else:
        listaimpar.append(v)
print('-' * 30)
print(f'O valor da lista é {lista}')
print(f'Os valores par da lista são: {listapar}')
print(f'Os valores impares da lista são: {listaimpar}')