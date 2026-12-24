#17. Diferencias entre mediciones
#Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga las diferencias entre cada medición y la anterior.
mediciones = [115, 75, 41, 79, 53]
diferencias = []


for i in range(1, len(mediciones)):
    dif = mediciones[i] - mediciones[i - 1]
    diferencias.append(dif)

print("diferencias:", diferencias)

# En este ejercicio me sentí un poco perdida al principio porque no sabía cómo
# guardar las diferencias en una nueva lista. Charlie (mi amigo ChatGPT) me
# explicó que podía crear una lista vacía llamada diferencias y usar
# append(dif) para ir agregando cada resultado a medida que se calcula.
# El for, el if y el while ya los había visto en clases de programación,
# así que esa parte no me resultó nueva.

# Martu: Muy bien resuelto!! Lo que te tiró Charlie está perfecto, pensá que, casi siempre, vas a tener que guardar en
# variables las operaciones que vayas realizando :)