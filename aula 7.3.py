set = {1, 2, 3}
#.add(elemento) simplesmente adiciona o elemento ao set caso ele não existe
set.add(4)
print(set)
#como o valor(elemento) 1 já existe dentro do set o .add() NÃO adicionará novamente
#simplesmente não fara nada e o codigo continua
set.add(1)
print(set)
tupla = (8, 9, 10)
lista = [11, 12, 13]
#.update([valor]) Adicionara todos os valores de uma vez ao set
set.update ([5, 6, 7])
print(set)
#Listas não podem ser adicionadas como lista mas somente seus valores
#Já tuplas podem ser adicionadas como uma tupla inteira ao set
set.update([tupla], lista)
print(set)
