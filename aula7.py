frutas = ["Maça","Banana", "Laranja" , 10, 5.5]

#Para chamar um item da lista o metodo é: <variavel lista> [<posição do item>]
print(frutas[3] + frutas[4])
#Para chamar um conjunto de itens da lista o metodo é:
# <variavel lista>[<posição inicial>:<posição final>]
#ATENÇÃO: esse metodo sempre trará os intens da posição inicial te um ITEM ANTES da posição final
print (frutas[1:5])

#.append(item) adicionara o item ao FINAL da lista
frutas.append("morango")
#.insert(posição, item") adicionara o item na POSIÇÃO INDICADA
frutas.insert(4,42)
#.extend(lista) adicionara TODOS OS ITENS de uma lista ao FINAL da outra
legumes = ["beterraba", "cenoura", "quiabo", 33, 4/3]
frutas.extend(legumes)
lista = ["maça",1,2]
lista.pop(1) #limpa o indicado e o retorna
print(lista)
lista.clear #limpa tudo
del lista[1] #limpa o indicado