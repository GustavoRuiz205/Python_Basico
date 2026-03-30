#  Média das notas

#  Média das notas
nota_1 = float(input('Insira a sua primeira nota:'))
nota_2 = float(input('Insira a sua segunda nota:')) 
nota_3 = float(input('Insira a sua terceira nota:'))
nota_4 = float(input('Insira a sua quarta nota:'))
media = (nota_1 + nota_2 + nota_3 + nota_4)/4

if media >= 5 :
    print('APROVADO, sua nota é:', media)
else:
    print('REPROVADO, sua nota é:', media)
