# 2) 1. Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 0 es no hambriento, 5 es muy hambriento.
#  Cuando se crea, arranca en nivel 3. Crear un método de instancia alimentar, que reciba una cantidad de comida y disminuya el hambre en esa cantidad.
#  Si el hambre llega a 0, imprimir "Estoy lleno!".
class Perro:
    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.hambre = 3

    def imprimir_atributos(self):
        print(self.color)
        print(self.nombre)
        print(self.raza)
        print(self.edad)
        print(self.hambre)

    def felizCumple(self):
        self.edad += 1

    def alimentar(self, cantidad):
        self.hambre -= cantidad
        if self.hambre < 0:
            self.hambre = 0
        if self.hambre == 0:
            print("Estoy lleno!")


perro1 = Perro("marron", "toby", "caniche")

perro1.imprimir_atributos()
perro1.felizCumple()
print(perro1.edad)

perro1.alimentar(1)
print(perro1.hambre)
perro1.alimentar(2)
print(perro1.hambre)

# Martu: Muy bien!!