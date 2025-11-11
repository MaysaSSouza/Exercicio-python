from datetime import datetime
dados = dict()
dados['nome'] = str(input('Nome: '))
ano = int(input('Ano de Nascimento: '))
dados['idade'] = datetime.now().year - ano
dados['ctps'] = int(input('Carteira de Trabalho (0 não tem):'))
if dados['ctps'] != 0:
    dados['contratação'] = int(input('Ano de Contratação: '))
    dados['salário'] = float(input('Salário: R$'))
anocontri = dados['contratação'] + 35
idadecont = anocontri - ano
dados['aposentadoria'] = idadecont
print('=-'* 30)
for k, v in dados.items():
    print(f'{k} tem o valor {v}')