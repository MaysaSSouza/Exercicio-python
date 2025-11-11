dados = list()
while True:
    nome = str(input('Digite o nome do aluno: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2
    dados.append([nome, [nota1, nota2], media])
    resposta = str(input('Deseja continuar [S/N]: '))
    if resposta in 'Nn':
        break
print('-=' * 20)
print(f'{"N.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-' * 30)
for i, a in enumerate(dados):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')
print('-='* 20)
while True:
    cont = int(input('Deseja saber informação de qual aluno? (999 parar) '))
    if cont == 999:
        print('Programa finalizado!')
        break
    if cont <= len(dados) -1:
        print(f'Aluno {dados[cont][0]} teve as notas {dados[cont][1]}.')
print('>>>> VOLTE SEMPRE <<<<<')


