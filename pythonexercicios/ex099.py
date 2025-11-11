def maior(* num):
    cont = maior = 0
    print('-=' * 30)
    print('Analisando os números passados...')
    for valor in num:
        print(f'{valor} ', end='', flush=True)
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor
        cont += 1
    print(f'Foram informados {cont}.')
    print(f'E o maior valor foi {maior}.')


maior(3, 6, 7)
maior(2, 6, 9, 10)
maior(1, 4, 9, 2, 5)
maior()