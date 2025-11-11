valor = list()
while True:
    n = int(input('Digite um valor: '))
    if n not in valor:
        valor.append(n)
        print('Valor inserido com sucesso!')
    else:
        print('Valor duplicado! Não pode ser inserido!')
    resp = str(input('Deseja continuar? [S/N]: ')).upper().strip()[0]
    if resp in 'Nn':
        break
print('-' * 30)
print(f'Fim do programa! Valores digitador {sorted(valor)}')