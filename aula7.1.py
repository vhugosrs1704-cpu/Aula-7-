lista = ["senac", 15, 5.55, 20-12]
print(lista[0])
print(lista[2] * lista[1])
print(83.25 - lista[3])
for i in lista[0]:
    print (i)

lista.append("FINAL")
print(lista)

lista.insert(3,25)
print(lista)

lista2 = ["novo começo", "meio", "fim"]
lista.extend(lista2)
print(lista)