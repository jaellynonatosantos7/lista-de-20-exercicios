estoque = [('arroz',20), ('feijao',20)]
estoque.append(('cuzcuz',16))
i=0 
while i < len(estoque):
    produto,quantidade = estoque[i]
    print(f'{produto}:{quantidade}' )
    i+=1