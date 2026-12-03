#Como fariamos para verificar se cada email em tentativas esta em cadastros? se ele for um email novo cadastre ele na variavel cadastradas
cadastrados = {"ana@email.com", "joao@email.com", "maria@email.com"}
tentativas = {"joao@email.com", "pedro@email.com", "ana@email.com", "lucas@email.com"}

print(cadastrados)
#O contador I ira se tornar cadaitem/valor dentro da lista de tentativas
for i in tentativas:
    #Como i vai se tornar um valor em tentativas podemos usa-lo para checar se este valor esta em cadastros
    if i in cadastrados:
        print(f"O email {i} ja esta cadastrado")
    else:
        cadastrados.add(i)
        print(f"o email {i} foi cadastrado")

print(cadastrados)