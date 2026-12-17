#Dada una cadena, imprimir la primer palabra (la cadena sólo contiene letras y espacios)
#cad= "Hooola mundo desde Python"

#pos= cad.index(" ")

#print(cad[:pos])

# Martu: Perfecto!! Te invito a que intentes resolverlo usando split() en lugar de index() :)

# VERSION CON SPLIT()

cad = "Hooola mundo desde Python"

palabras = cad.split(" ")

print(palabras[0])

# Martu: Genial!!