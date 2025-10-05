notas = [10,8,7,5]
total = 0
i = 10
while i < len (notas):
    total+=notas[1]
    i+=1
media= total/len(notas)
if media >=6:
    print('Aprovado')
else:
    print('Reprovado')