numero = int(input('Digite um número inteiro: '))
print('''Escolha uma das opções:
[1] Converte para Binário
[2] Converte para Octal
[3] Converte para Hexadecimal''')
opcoes = int(input('Sua opção: '))
if opcoes == 1:
    print('{} convertido para Binário é igual a {}'.format(numero, bin(numero)[2:]))
elif opcoes == 2:
    print('{} convertido para Octal é igual a {}.'.format(numero, oct(numero)[2:]))
elif opcoes == 3:
    print('{} convertido para Hexadecimal é igual a {}.'.format(numero, hex(numero)[2:]))
else:
    print('Opção inválida! Tente outra!')