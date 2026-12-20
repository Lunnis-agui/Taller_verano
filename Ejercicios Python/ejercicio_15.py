#15. Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas (x, y) y cuyos valores indican el contenido de cada posición.
#mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}
#Dada la posición actual del robot y un desplazamiento (dx, dy):
#- Calcular las coordenadas de destino.
#- Indicar si el destino pertenece a la zona explorada.
#- Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no contener un obstáculo).
#El programa debe funcionar también cuando el destino no existe en el diccionario, sin generar un error.

terreno = {   (0, 0): "libre", (1, 0): "obstaculo",  (2, 0): "libre",  (0, 1): "victima",   (1, 1): "libre",   (2, 1): "libre"}

x, y = 0, 0
dx, dy = 1, 0

dest = (x + dx, y + dy)

cont = terreno.get(dest, "desconocido") # Martu: muy bien poniendo un valor por defecto! :)

expl = dest in terreno
avanza = expl and cont != "obstaculo"

print("Destino:", dest)
print("Zona explorada:", expl)
print("Puede desplazarse:", avanza)

# Martu: Impecable