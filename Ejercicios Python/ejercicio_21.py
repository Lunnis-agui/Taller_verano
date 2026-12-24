#21. Decisiones de un robot
#Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho. Un obstáculo se considera cercano cuando está a menos de 20 cm.
import random 
# Repetimos 20 veces para ver qué hace el robot en cada caso.
for i in range(20):
    # Le damos una distancia random a cada sensor.
    frente = random.randint(1, 40)
    izq = random.randint(1, 40)
    der = random.randint(1, 40)

    #vemos si hay algun obstaculo cerca.
    obs_frente = frente < 20
    obs_izq = izq < 20
    obs_der = der < 20

    #si tiene libre adelante, avanza.
    if not obs_frente:
        accion = "Avanzar"

    #si esta todo bloqueado, tiene que retroceder.
    elif obs_izq and obs_der:
        accion = "Retroceder"

    #si tiene los dos lados libres, se fija donde hay mas espacio.
    elif not obs_izq and not obs_der:
        if der >= izq:
            accion = "Girar a la derecha"
        else:
            accion = "Girar a la izquierda"

    #si puede pasar por la izquierda, va para ese lado.
    elif not obs_izq:
        accion = "Girar a la izquierda"

    #si no, gira para la derecha.
    else:
        accion = "Girar a la derecha"

    #mostramos las distancias y que decidio hacer.
    print("Vuelta", i + 1, "- frente:", frente,
          "cm, izquierda:", izq, "cm, derecha:", der,
          "cm ->", accion)

#Me maree un poco con tantas condiciones y tuve que ir probando
#las distintas posibilidades para entender bien que hacia el robot
#Si parece muy proligo le pido aveces a charlie que me ordene el codigo 
#Tengo miedo siento que el simulador cada vez esta mas cerca D:
