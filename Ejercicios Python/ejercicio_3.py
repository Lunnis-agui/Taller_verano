#Dada una lista y un elemento, imprimir la lista a partir de ese elemento. Por ejemplo, si la lista es [4, 8, 3, 2, 7, 5] y el elemento es 3, imprimir [3, 2, 7, 5]
# lista = [4, 8, 3, 2, 7, 5]
# elem = 7

# pos = lista.index(elem)

# print(lista[pos:])

# Martu: Impecable!! Como TODO bonus, podés buscar cómo hacer para verificar que el elemento existe en la lista
# antes de intentar obtener su posición.

# VERSION CON BONUS

lista = [4, 8, 3, 2, 7, 5]
elem = 8

if elem in lista:
    pos = lista.index(elem)
    print(lista[pos:])
else:
    print("el elemento no existe en la lista")

# Martu: Excelente!!