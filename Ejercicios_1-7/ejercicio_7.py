#Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual.

lista = [1, 2, 3, 4, 5]

if len(lista) > 1:
    lista = lista[1:] + lista[:1]

print(lista)