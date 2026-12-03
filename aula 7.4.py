#O que diferenci o set de dicionario é o tratamento de seus valores
#Se o valor vier como uma (<chave/key:<valor>) a variavel é dicionario caso não ela é uma variavel set
dicionario = {"nome": "patrick", "idade": 20}

print(dicionario.keys)

#Para chamar o valor dentro de um dicionario temos que chamar a CHAVE/KEY dele
print(dicionario["nome"])

#Para trocar o valor de uma chave/key nos chamamos e redeclaramos ela com o valor novo
dicionario["nome"] = "Joao"

#Para adicionar uma chave/key nova com um valor simplesmente chamamos o dicionario com
#o nome da chave que queremos criar e declaramos o seu valor
#Se a chave NÃO EXISTIR ela é AUTOMATICAMENTE CRIADA no dicionario
print(dicionario)
dicionario["cidade"] = "Rio de janeiro"
print(dicionario)

#inserção multipla
dicionario.update({"d":4, "C":3})

#.keys() retornaa as CHAVES/KEYS do dicionario somente
print(dicionario.keys())

#.values() retornara os VALORES do dicionario somente
print(dicionario.values())

#.setdefault(<chave/key>, <valor>) retorna a chave especificada caso a chave/key
# NÂO EXISTIR ele automaticamente cria a chave com o valor indicado 
print(dicionario.setdefault("nota", 0))

#A variavel Novodicionario exemplo sera criada com os valores da variavel dicionario
#(o dicionario em si) E TAMBEM com a chave extra colocada depois do simbolo
Novodicionario = dicionario | {"Time favorito" : "Manchester United"}
print(Novodicionario)

#Comando.pop(<chave/key>) remove a CHAVE/KEY e seu VALOR com retorno para o VALOR reutilizado
print(dicionario.pop("Email"))

#O comando.pop(<chave/key, <valor>) removera a chave/key e o seu valor e caso a 
#chave NÃO EXISTA ele retornara o VALOR INDICADO  no comando ao inves de retornar nada
print(dicionario.pop("Aprovado", "Não encontrado"))

#comando popitem() removera a ultima chave/key e seu valor adicionados
#ao dicionario retornando ambos a chave/key e seu valor
print(dicionario.popitem())

#comando del <variavel dicionario>[<chave>] removera a chave/key e seu valor do dicionario
#e NÃO retornara nenhum valor
del dicionario ["cidade"]
print(dicionario)

#Comando . clear() ira excluir TUDO do dicionario e retornara ele VAZIO
dicionario.clear()
print(dicionario)