def mas_cercano(conjunto, numero):
    numeros = list(conjunto)
    cercano = numeros[0]

    for num in numeros:
        distancia = num - numero
        if distancia < 0:
            distancia = distancia * -1 # TODO (Martu): Investigar la función abs() de python... :)
        distancia_cercano = cercano - numero
        if distancia_cercano < 0:
            distancia_cercano = distancia_cercano * -1
        if distancia < distancia_cercano:
            cercano = num

    return cercano

print(mas_cercano({4, 6, 12, 15, 22}, -9))

# Martu: Muy bien!! Te invito a que uses la función abs() para simplificar el cálculo de la distancia!! :)