def invertir_palabras(cadena):
    palabras = cadena.split()
    resultado = ""

    for palabra in palabras:
        if resultado != "":
            resultado = resultado + " "
        resultado = resultado + palabra[::-1]

    return resultado

print(invertir_palabras("esto es ejemplo"))
print(invertir_palabras("esto es otro ejemplo"))

# Martu: Muy bien!