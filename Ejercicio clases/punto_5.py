#5. Rediseñar el ejemplo de Rectángulo y Círculo, porque hay algunos métodos que seguramente sean comunes o tengan alguna parte en común. STR, superficie, perímetro por ejemplo. Tengo que agregar: Cuadrado, Rombo, Polígono, Trapecio.
#  La clase Cuadrado, hereda de Rectángulo? O Rectángulo hereda de Cuadrado? O ninguna de las dos?

import math

class Figura:
    def __str__(self):
        texto = "Superficie: " + str(self.superficie())
        texto = texto + " - Perimetro: " + str(self.perimetro())
        return texto


class Poligono(Figura):
    pass


class Rectangulo(Poligono):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def superficie(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * self.base + 2 * self.altura


class Cuadrado(Rectangulo):
    def __init__(self, lado):
        self.base = lado
        self.altura = lado


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def superficie(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


class Rombo(Poligono):
    def __init__(self, diagonal_mayor, diagonal_menor, lado):
        self.diagonal_mayor = diagonal_mayor
        self.diagonal_menor = diagonal_menor
        self.lado = lado

    def superficie(self):
        return self.diagonal_mayor * self.diagonal_menor / 2

    def perimetro(self):
        return 4 * self.lado


class Trapecio(Poligono):
    def __init__(self, base_mayor, base_menor, altura, lado1, lado2):
        self.base_mayor = base_mayor
        self.base_menor = base_menor
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2

    def superficie(self):
        return (self.base_mayor + self.base_menor) * self.altura / 2

    def perimetro(self):
        return self.base_mayor + self.base_menor + self.lado1 + self.lado2


rectangulo = Rectangulo(8, 4)
cuadrado = Cuadrado(5)
circulo = Circulo(3)
rombo = Rombo(8, 6, 5)
trapecio = Trapecio(8, 4, 3, 4, 4)

print(rectangulo)
print(cuadrado)
print(circulo)
print(rombo)
print(trapecio)

# creo que nunca me maree tanto con un código.
# confieso que le pedí ayuda a la IA con las fórmulas y para ordenar un poco el código.