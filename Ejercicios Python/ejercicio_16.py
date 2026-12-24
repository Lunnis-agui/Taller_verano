#16. Análisis de palabras
#Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras y cuyos valores sean la cantidad de letras.

palabras = ["o", "sensor", "pala", "motor"] 
analisis = {} # creamos un diccionario vacio para guardar palabra y cantidad de letras .


for palabra in palabras: # recorremos cada palabra de la lista.
    analisis[palabra] = len(palabra)

print("cantidad de letras:", analisis)

# Martu: Excelente!! :)