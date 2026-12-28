#6 Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
def contar_digitos(cadena):
    cantidad = 0

    for caracter in cadena:
        if caracter in "0123456789":
            cantidad += 1

    return cantidad


print(contar_digitos("aca tenemos 2 dígitos"))

# Martu: Excelente!!!! También existe la función isdigit() de Python que puede simplificar este código, pero así está 
# perfecto!
