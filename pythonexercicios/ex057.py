sexo = str(input('Qual é p sexo? [F/M]')).upper()[0].strip()
while sexo not in 'FfmM':
    sexo = str(input('Sexo inválido, Digite novamente? [F/M]')).upper()[0].strip()
print('Sexo {} validado com sucesso!'.format(sexo))
