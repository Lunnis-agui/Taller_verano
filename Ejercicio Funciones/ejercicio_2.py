#2 Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.
def contar_puntos(cadena):
    cantidad = 0
    for caracter in cadena:
        if caracter == ".":
            cantidad += 1

    return cantidad


print(contar_puntos(".....casa"))
print(contar_puntos("..........gato"))