agenda=[('Luna', '83998234561', 'luna123@email.com')]
agenda.append(('Maria','83991362948', 'maria975@email.com'))
i=0
while i <len(agenda):
    nome, telefone, email=agenda[i]
    print(f'{nome}-{telefone}-{email}')
    i+=1