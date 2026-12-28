#2 Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.
def contar_puntos(cadena):
    cantidad = 0
    for caracter in cadena:
        if caracter == ".":
            cantidad += 1

    return cantidad


print(contar_puntos(".....casa.")) # BUG (Martu): Acá, el código imprime que la cadena tiene 6 puntos, cuando en realidad debería contar solo los 5 
                                    # puntos al comienzo.
print(contar_puntos("..........gato"))

# Martu: Rehacer. El código actual cuenta todos los puntos, no solo los del comienzo... :)