conjunto1 = {5,6,7}
conjunto2 = {10,11,12}
conjunto_unido=conjunto1.union(conjunto2)
soma=0 
i=0 
conjunto_lista=list(conjunto_unido)
while i < len(conjunto_lista):
  soma+=conjunto_lista[i]
  i+=1
print(soma)