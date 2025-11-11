from ex115a.utilidadescev.dados import *
from ex115a.arquivo import *
from time import sleep

arq = 'CursoPython.txt'

if not arquivoexiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu(['Consultar pessoa:', 'Cadastrar pessoa: ', 'Sair do sistemas: '])
    if resposta == 1:
        lerarquivo(arq)
    elif resposta == 2:
        cabecalho('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = leiaint('Idade: ')
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        cabecalho('Saindo do sistema... Até logo')
        break
    else:
        cabecalho('\033[0;31mErro! Digite uma opção válida\033[m')
    sleep(2)
