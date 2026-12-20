#11. Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.
#Ejemplo: [10, 20, 30, 40, 50], N = 3 → [40, 50, 10, 20, 30]
val = [15, 35, 55, 75, 95, 115, 135, 155]
pos = 3

res = val[pos:] + val[:pos]

print(res)

# Martu: Muy bien!