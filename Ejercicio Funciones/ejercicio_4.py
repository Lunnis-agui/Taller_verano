# 4 Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un .
#  "esto es ejemplo"->"Esto es ejemplo."
def formato_correcto(cadena):
    cadena = cadena.capitalize() #segun chatgpt capitalize() pone la primera letra en mayúscula
    if cadena[-1] != ".":
        cadena = cadena + "."

    return cadena


print(formato_correcto("esto es ejemplo"))
print(formato_correcto("harry potter."))

# Martu: Muy bien! Como TODO, podrías intentar manejar los casos en los que la cadena esté vacía  tenga más de un punto final.