#Dada una lista y un elemento, imprimir la lista a partir de ese elemento. Por ejemplo, si la lista es [4, 8, 3, 2, 7, 5] y el elemento es 3, imprimir [3, 2, 7, 5]
lista = [4,8,3,2,7,5]
elem= 3

pos = lista.index(elem)

print(lista[pos:])