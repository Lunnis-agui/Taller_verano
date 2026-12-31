# 1) Crear la clase Perro, con los atributos color, nombre, edad, raza. Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0. 
# Crear un método que imprima todos los atributos. Crear un método de instancia felizCumple, que aumenta la edad en 1.
class Perro:
    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0

    def imprimir_atributos(self):
        print(self.color)
        print(self.nombre)
        print(self.raza)
        print(self.edad)

    def felizCumple(self):
        self.edad += 1


perro1 = Perro("marron", "toby", "caniche")

perro1.imprimir_atributos()
perro1.felizCumple()
print(perro1.edad)
perro1.felizCumple()
perro1.felizCumple()
perro1.felizCumple()
print(perro1.edad)

# Martu: Muy bien!!!