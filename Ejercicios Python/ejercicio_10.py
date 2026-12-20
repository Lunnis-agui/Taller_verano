#10. Dado un número entero, imprimir la cantidad de ceros que hay al final del número.
valor = 72840000
cantidad_ceros = 0

if valor == 0:
    cantidad_ceros = 1
else:
    while valor > 0 and valor % 10 == 0:
        cantidad_ceros += 1
        valor //= 10
print(cantidad_ceros)

 # Gonzalo: OK!