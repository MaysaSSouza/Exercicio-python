def notas(*n, sit=False):
    '''
    Função para ler várias notas e dê a média de alunos
    :param n: valor de várias notas
    :param sit: situação, opcional referente a média
    :return: dicionário com informações da turma
    '''
    r = dict()
    r['Total'] = len(n)
    r['Maior'] = max(n)
    r['Menor'] = min(n)
    r['Média'] = sum(n)/len(n)
    if r['Média'] >= 7:
        r['Situação'] = 'Ótima'
    elif r['Média'] >= 5:
        r['Situação'] = 'Boa'
    else:
        r['Situação'] = 'Ruim'
    return r


resp = notas(8.0, 1.1, 2.2, sit=True)
print(resp)