#8 Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None. 
# "Esto es una estatua", "st"->13 / "Esto es una estatua", "una" -> None
def segunda_vez(c1, c2):
    pos = 0
    veces = 0

    while pos <= len(c1) - len(c2):
        if c1[pos:pos + len(c2)] == c2:
            veces += 1
            if veces == 2:
                return pos
        pos += 1
    return None


print(segunda_vez("esto es una estatua", "es"))
print(segunda_vez("esto es una estatua", "una"))

# Martu: Excelente!