#13. Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, o False en caso contrario:
#- Tiene exactamente nueve caracteres.
#- Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
#- Los tres caracteres centrales son diferentes entre sí.
#Ejemplo: "ABC123CBA" → True.
 #Ejemplo: "ABC121CBA" → False.
cad = "sol435loz"

lon = len(cad) == 9

pri = cad[:3]
ult = cad[-3:][::-1]
sim = pri == ult

cen = cad[3:6]
dist = (cen[0] != cen[1] and cen[1] != cen[2] and cen[0] != cen[2])

res = lon and sim and dist

print(res)

# Martu: Muy bien!