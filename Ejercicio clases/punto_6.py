
#6. *Perros que comen, juegan y duermen*

#Continuar con la clase Perro del ejercicio 5 (pero hacerlo en otro archivo!).

#a) Agregar dos atributos con valores entre 0 y 5: hambre, que arranca en 3 (0 es no hambriento, 5 es muy hambriento), y energia, que 
#arranca en 5. Ninguno puede salirse de ese rango en ningún momento.

#b) Crear el método alimentar(cantidad), que disminuye el hambre en esa cantidad y devuelve la comida que sobró. Si el hambre queda 
#en 0, imprime el nombre y "Estoy lleno!".

#c) Crear el método puedeJugar(), que devuelve True si tiene al menos 2 de energía y su hambre es menor a 5. Si no, devuelve False.

#d) Crear el método jugar(otroPerro). Si los dos pueden jugar, cada uno pierde 2 de energía y suma 1 de hambre, y el método 
#devuelve True. Si alguno no puede, o si es el mismo perro, no cambia nada y devuelve False.

#e) Crear el método dormir(), que lleva la energía a 5 y suma 1 de hambre.

#f) Fuera de la clase, crear la función repartirComida(perros, porciones), que recibe una lista de perros y una 
#cantidad de porciones. Las reparte de a una, siempre al perro que tenga más hambre en ese momento (si hay empate, al que está 
#primero en la lista). Termina cuando no quedan porciones o cuando nadie tiene hambre, y devuelve las porciones que sobraron.
class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []
        self.hambre = 3
        self.energia = 5

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad <= 7:
            return "adulto"
        else:
            return "mayor"

    def edadHumana(self):
        if self.edad == 0:
            return 0
        elif self.edad == 1:
            return 15
        elif self.edad == 2:
            return 24
        else:
            return 24 + (self.edad - 2) * 5

    def felizCumple(self):
        etapa_antes = self.etapa()
        self.edad += 1
        etapa_despues = self.etapa()

        if etapa_antes != etapa_despues:
            print(
                f"Aviso: {self.nombre} pasó de etapa "
                f"{etapa_antes} a {etapa_despues}."
            )

    def vacunar(self, vacuna):
        if vacuna in self.vacunasRecibidas:
            return False

        self.vacunasRecibidas.append(vacuna)
        return True

    def vacunasFaltantes(self):
        faltantes = []

        for vacuna in self.vacunasObligatorias:
            if vacuna not in self.vacunasRecibidas:
                faltantes.append(vacuna)

        return faltantes

    def alimentar(self, cantidad):
        if cantidad < 0:
            return 0

        if cantidad <= self.hambre:
            self.hambre -= cantidad
            sobra = 0
        else:
            sobra = cantidad - self.hambre
            self.hambre = 0

        if self.hambre == 0:
            print(self.nombre, "Estoy lleno!")

        return sobra

    def puedeJugar(self):
        return self.energia >= 2 and self.hambre < 5

    def jugar(self, otroPerro):
        if otroPerro is self:
            return False

        if not self.puedeJugar() or not otroPerro.puedeJugar():
            return False

        self.energia -= 2
        self.hambre += 1
        otroPerro.energia -= 2
        otroPerro.hambre += 1

        return True

    def dormir(self):
        self.energia = 5
        self.hambre += 1

        if self.hambre > 5:
            self.hambre = 5

    def mostrar(self):
        faltantes = len(self.vacunasFaltantes())

        print(f"{self.nombre} ({self.raza}, {self.color})")
        print(f"Edad: {self.edad} ({self.edadHumana()} en años humanos)")
        print(f"Etapa: {self.etapa()}")
        print(f"Le faltan {faltantes} vacunas obligatorias")


def repartirComida(perros, porciones):
    sobrantes = porciones

    while sobrantes > 0:
        indice_mas_hambriento = -1
        mayor_hambre = 0

        for i in range(len(perros)):
            if perros[i].hambre > mayor_hambre:
                mayor_hambre = perros[i].hambre
                indice_mas_hambriento = i

        if indice_mas_hambriento == -1:
            break

        perros[indice_mas_hambriento].alimentar(1)
        sobrantes -= 1

    return sobrantes


luna = Perro("negro", "Luna", "caniche")
bolt = Perro("marrón", "Bolt", "mestizo")
beethoven = Perro("blanco", "Beethoven", "san bernardo")

print("Hambre inicial de Luna:", luna.hambre, "| Energía:", luna.energia)

sobra = luna.alimentar(5)
print("Sobra tras alimentar(5):", sobra, "| Hambre de Luna:", luna.hambre)

print("Luna juega con Luna:", luna.jugar(luna))
print("Luna juega con Bolt:", luna.jugar(bolt))

print("Luna:", luna.energia, "de energía y", luna.hambre, "de hambre")
print("Bolt:", bolt.energia, "de energía y", bolt.hambre, "de hambre")

luna.dormir()
print("Luna después de dormir:", luna.energia, "de energía y", luna.hambre, "de hambre")

perros = [luna, bolt, beethoven]

sobrantes = repartirComida(perros, 4)
print("Porciones sobrantes:", sobrantes)

sobrantes_extra = repartirComida(perros, 10)
print("Porciones sobrantes si ya no tienen hambre:", sobrantes_extra)