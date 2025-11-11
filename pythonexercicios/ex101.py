def voto(ano):
    from datetime import date
    anoatual = date.today().year
    idade = anoatual - ano
    if idade < 16:
        print(f'Com a idade de {idade} anos. Não Vota!!')
    elif 16 <= idade < 18 or idade > 65:
        print(f'Com a idade de {idade} anos. O voto é Opcional!')
    else:
        print(f'Com a idade de {idade} anos. O voto é Obrigatório!')


nasci = int(input('Digite um ano:'))
voto(nasci)
