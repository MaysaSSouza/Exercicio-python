nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) / 2
if media < 5:
    print('Você teve uma média de {:.2f}, você esta REPROVADO!'.format(media))
elif media <= 6.9:
    print('Você teve uma média de {:.2f}, você esta de RECUPERAÇÃO!'.format(media))
else:
    print('Você passou de ano com uma média de {:.2f}, Parabéns!'.format(media))
