#16. Análisis de palabras
#Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras y cuyos valores sean la cantidad de letras.

palabras = ["robot", "sensor", "pala", "motor"] 
analisis = {} # creamos un diccionario vacio para guardar palabra y cantidad de letras .


for palabra in palabras: # recorremos cada palabra de la lista.
    analisis[palabra] = len(palabra)

print("16. Cantidad de letras:", analisis)

