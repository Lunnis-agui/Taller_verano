# 3) Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. 
# Crear un método que calcule el área. Crear un método que calcule el perímetro.
import math #investigando y renegando para poder simplificar las cuentas charlie me recomendo esta libreria que es para simplificar las cuentas

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio


circulo1 = Circulo(5)

print(circulo1.calcular_area())
print(circulo1.calcular_perimetro())

# Martu: Excelente!