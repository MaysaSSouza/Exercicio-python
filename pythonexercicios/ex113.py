def leiaint(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('\033[0;31mERRO! Digite um número inteiro válido!!\033[m')
            continue
        except (KeyboardInterrupt):
            print('\033[0;31mUsuário preferiu não informar o número!\033[m')
            return 0
        else:
            return n


def leiafloat(msg):
    while True:
        try:
            f = float(input(msg))
        except (ValueError, TypeError):
            print('\033[0;31mERRO! Digite um número real válido!!\033[m')
            continue
        except (KeyboardInterrupt):
            print('\033[0;31mUsuário preferiu não informar o número!\033[m')
            return 0
        else:
            return f


n = leiaint('Digite um numero inteiro: ')
f = leiafloat('Digite um numero real: ')
print(f'Você acabou de digitar o número {n} e o número real {f}')
