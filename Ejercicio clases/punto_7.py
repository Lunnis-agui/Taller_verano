#7. *Círculos en el mapa*

#En el mapa de un robot de rescate, cada zona peligrosa se representa con un círculo. Crear la clase Circulo, con los atributos x, y 
#(la posición del centro) y radio.

#a) Crear el constructor, que recibe x, y, radio.

#b) Crear los métodos area() y perimetro().

#c) Crear el método escalar(factor), que multiplica el radio por ese factor.

#d) Crear el método distancia(x, y), que devuelve la distancia entre el centro del círculo y ese punto. Se calcula como la raíz 
#cuadrada de (diferencia en x)² + (diferencia en y)². Se puede usar math.sqrt.

#e) Crear el método contienePunto(x, y), que devuelve True si el punto está dentro del círculo o justo en el borde.

#f) Crear el método relacion(otroCirculo), que compara la distancia entre los dos centros con los radios, y devuelve:

#"separados", si la distancia es mayor que la suma de los radios.
#"uno dentro del otro", si la distancia es menor o igual que la diferencia entre el radio más grande y el más chico.
#"se tocan", en cualquier otro caso.

#g) Fuera de la clase, crear la función esSeguro(x, y, zonas), que recibe un punto y una lista de círculos, y devuelve True si el 
#punto no está dentro de ninguno.

#h) Fuera de la clase, crear la función caminoSeguro(puntos, zonas), que recibe una lista de tuplas (x, y) y una lista de círculos, y devuelve 
#el primer punto peligroso del camino. Si todos son seguros, devuelve None.

#Ayuda: conviene dibujar los tres casos del punto f en papel antes de programarlos.
import math
class Circulo:
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio

    def escalar(self, factor):
        self.radio = self.radio * factor

    def distancia(self, x, y):
        dx = self.x - x
        dy = self.y - y
        return math.sqrt(dx ** 2 + dy ** 2)

    def contienePunto(self, x, y):
        return self.distancia(x, y) <= self.radio

    def relacion(self, otroCirculo):
        distancia_centros = self.distancia(otroCirculo.x, otroCirculo.y)
        suma_radios = self.radio + otroCirculo.radio
        diferencia_radios = abs(self.radio - otroCirculo.radio)

        if distancia_centros > suma_radios:
            return "separados"
        elif distancia_centros <= diferencia_radios:
            return "uno dentro del otro"
        else:
            return "se tocan"


def esSeguro(x, y, zonas):
    for zona in zonas:
        if zona.contienePunto(x, y):
            return False

    return True


def caminoSeguro(puntos, zonas):
    for punto in puntos:
        x = punto[0]
        y = punto[1]

        if not esSeguro(x, y, zonas):
            return punto

    return None

z1 = Circulo(0, 0, 5)
z2 = Circulo(20, 0, 5)
z3 = Circulo(1, 0, 1)

print(f"Area z1: {z1.area():.2f}")
print(f"Perimetro z1: {z1.perimetro():.2f}")
print(f"Distancia z1 a (3, 4): {z1.distancia(3, 4):.2f}")
print("z1 contiene (5, 0) [borde]:", z1.contienePunto(5, 0))
print("z1 contiene (6, 0):", z1.contienePunto(6, 0))
print("Relacion z1 y z3:", z1.relacion(z3))

z4 = Circulo(8, 0, 5)
print("Relacion z1 y z4:", z1.relacion(z4))

z1.escalar(2)
print(f"Nuevo radio z1: {z1.radio:.2f}")

zonas = [z1, z2]
print("Es seguro (15, 0):", esSeguro(15, 0, zonas))

camino = [(15, 0), (12, 0), (2, 0), (18, 0)]
print("Primer punto peligroso:", caminoSeguro(camino, zonas))

# Charlie me recomendó usar .2f para que me dé el número con solo dos decimales nomas.