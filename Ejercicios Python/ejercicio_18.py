# 18. Descarga de una batería
#El programa genera un número secreto entre 1 y 100. 
#import random # poner esta línea al principio para importar la librería de generación de números aleatorios.
#nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!
#El usuario debe intentar adivinarlo ingresando números.
#Después de cada intento, el programa debe indicar si el número secreto es mayor o menor que el ingresado.
#Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.)
import random  # Importamos random para generar un número al azar.
nume = random.randint(1, 100) # Elegimos un número secreto entre 1 y 100, incluyendo los extremos.

intentos = 0

num = int(input("adivina el numero secreto (1 al 100): "))

# Repetimos mientras el usuario no acierte.
while num != nume:
    # Sumamos uno porque se realizó otro intento.
    intentos += 1
    if num < nume:
        print("El número secreto es mayor.")
    else:
        print("El número secreto es menor.")

    # Pedimos otro número para continuar.
    num = int(input("Probá de nuevo: "))

# Contamos también el intento correcto.
intentos += 1

print("lo adivinaste con", intentos, "intentos.")

# Martu: Genial!
