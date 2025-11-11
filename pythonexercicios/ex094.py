dados = dict()
lista = list()
soma = media = 0
while True:
    dados.clear()
    dados['nome'] = str(input('Nome: '))
    while True:
        dados['sexo'] = str(input('Sexo: [M/F]')).upper().strip()[0]
        if dados['sexo'] in 'MF':
            break
        print('ERRO! Digite um valor válido! [M/F]')
    dados['idade'] = int(input('Idade: '))
    soma += dados['idade']
    lista.append(dados.copy())
    while True:
        resp = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
        if resp in 'SN':
            break
        print('ERRO! Digite um valor válido! [S/N] ')
    if resp in 'Nn':
        break
print('-='* 30)
print(f'A) Total de {len(lista)} pessoas cadastradas.')
media = soma / len(lista)
print(f'B) A média de idades é {media:5.2f} anos.')
print('C) As mulheres cadastradas foram: ', end='')
for p in lista:
    if p['sexo'] == 'F':
        print(f'{p['nome']} ', end='')
print()
print('D) Lista das pessoas fora da média:')
for p in lista:
    if p['idade'] >= media:
        print('   ', end='')
        for k, v in p.items():
            print(f'{k} = {v}; ', end='')
        print()
print('>>>PROGRAMA ENCERRADO<<<')