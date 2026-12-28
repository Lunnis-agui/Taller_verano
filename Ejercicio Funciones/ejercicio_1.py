#1 Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres.
# Si tiene un nro impar de caracteres, completar el último par con guión bajo.

def dividir_cadena(cadena):
    if len(cadena) % 2 != 0:
        cadena = cadena + "_"

    pares = []

    for i in range(0, len(cadena), 2):  # recorre las posiciones de dos en dos.
        par = cadena[i:i + 2]
        pares.append(par)

    return pares

print(dividir_cadena("auto")) #ejemplo de par
print(dividir_cadena("par")) #ejemplo de impar

# Martu: Muy bien!