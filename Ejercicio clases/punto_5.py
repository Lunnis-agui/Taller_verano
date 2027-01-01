#5. *Perro con ficha veterinaria*
#Crear la clase Perro, con los atributos color, nombre, raza, edad y vacunasRecibidas.

#a) Crear el constructor, que recibe color, nombre y raza. La edad arranca en 0 y vacunas arranca como una lista vacía.

#b) Crear el atributo vacunasObligatorias, con la lista ["rabia", "moquillo", "parvovirus"]. ¿Es de clase o de instancia este atributo?

#c) Crear el método etapa(), que devuelve "cachorro" si tiene menos de 1 año, "adulto" si tiene entre 1 y 7, y "mayor" si tiene 8 o más.

#d) Crear el método edadHumana(), que devuelve la edad equivalente en años humanos: el primer año vale 15, el segundo vale 9, y cada uno de los 
#siguientes vale 5. Un perro de 0 años tiene 0 años humanos.

#e) Crear el método felizCumple(), que aumenta la edad en 1. Si con ese cumpleaños cambió de etapa, además imprime un aviso.

#f) Crear el método vacunar(vacuna). Si el perro no tenía esa vacuna, la agrega a su lista y devuelve True. Si ya la tenía, no la repite y devuelve False.

#g) Crear el método vacunasFaltantes(), que devuelve una lista con las vacunas obligatorias que todavía no tiene.

#h) Crear el método mostrar(), que imprime la ficha completa, con este formato:
#Luna (caniche, negro)
#Edad: 3 (29 en años humanos)
#Etapa: adulto
#Le faltan 2 vacunas obligatorias
#Para pensar: ¿Qué pasaría si vacunasRecibidas también fuera de clase?

class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color= color
        self.nombre= nombre
        self.raza= raza
        self.edad= 0
        self.vacunasRecibidas= []

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad <= 7:
            return "adulto"
        else:
            return "mayor"

    def edadHumana(self):
        if self.edad== 0:
            return 0
        elif self.edad== 1:
            return 15
        elif self.edad== 2:
            return 24
        else:
            return 24 + (self.edad - 2) * 5

    def felizCumple(self):
        etapa_antes= self.etapa()
        self.edad += 1
        etapa_despues= self.etapa()
        if etapa_antes != etapa_despues:
            print(f"aviso: {self.nombre} paso de etapa {etapa_antes} a {etapa_despues}.")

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

    def mostrar(self):
        faltantes = len(self.vacunasFaltantes())
        print(f"{self.nombre} ({self.raza}, {self.color})")
        print(f"Edad: {self.edad} ({self.edadHumana()} en años humanos)")
        print(f"Etapa: {self.etapa()}")
        print(f"Le faltan {faltantes} vacunas obligatorias")


luna = Perro("negro", "Luna", "caniche")
luna.vacunar("rabia")
luna.edad = 3
luna.mostrar()

luna.felizCumple()
luna.vacunar("moquillo")
luna.mostrar()

# si vacunasRecibidas fuera de clase, todos los perros compartirían la misma lista.
# vacunar a uno agregaría esa vacuna para todos.