valor1 = int(input('Primeiro valor: '))
valor2 = int(input('Segundo valor: '))
opcao = 0
while opcao != 5:
    print('''    [1] Somar
    [2] Multiplicar
    [3] Maior
    [4] Novos número
    [5] Sair do programa''')
    opcao = int(input('>>>> Qual é a sua opção? <<<<< '))
    if opcao == 1:
        soma = valor1 + valor2
        print('{} + {} = {}'.format(valor1, valor2, soma))
    elif opcao == 2:
        mult = valor1 * valor2
        print('{} x {} = {}'.format(valor1, valor2, mult))
    elif opcao == 3:
        if valor1 > valor2:
            maior = valor1
        else:
            maior = valor2
        print('Entre {} e {}, o maior valor é {}'.format(valor1, valor2, maior))
    elif opcao == 4:
        print('Informe os números novamente')
        valor1 = int(input('Primeiro valor:'))
        valor2 = int(input('Segundo valor: '))
    elif opcao == 5:
        print('Finalizando...')
    else:
        print('Opção inválida!')
    print('=-=' * 10)
print('Fim do programa')