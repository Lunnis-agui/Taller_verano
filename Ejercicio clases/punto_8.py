#8. *Torneo de robots*

#Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"), fuerza (valor entre 1 y 10), vivo (arranca en True) y victorias (arranca en 0).

#a) Crear estos atributos decidiendo si son de clase o de instancia0:

#fuerzaMaxima, con valor 10.
#bonus, con valor 3.
#ventajas, con el diccionario {"fuego": "planta", "planta": "agua", "agua": "fuego"}. Significa que fuego le gana a planta, planta le gana a agua y agua le gana a fuego.

#b) Crear el constructor, que recibe nombre, tipo y fuerza. Si la fuerza es menor a 1, queda en 1. Si supera la máxima, queda en la máxima.

#c) Crear el método agregarFuerza(valor), que aumenta la fuerza sin superar la máxima. Si el robot no está vivo, no hace nada.

#d) Crear el método poder(otroRobot), que devuelve la fuerza con la que pelea contra ese rival: su fuerza, más el bonus si su tipo le gana al tipo del otro.

#e) Crear el método luchar(otroRobot), que devuelve el robot ganador, con estas reglas:

#Si alguno de los dos no está vivo, o si es el mismo robot, no hay pelea: devuelve None y no cambia nada.
#Gana el que tiene más poder. Al ganador se le resta de su fuerza el poder del perdedor (pero nunca baja de 1) y suma una victoria. El perdedor deja de estar vivo.
#Si tienen el mismo poder, los dos dejan de estar vivos y devuelve None.

#f) Fuera de la clase, crear la función torneo(robots), que recibe una lista de robots. El primero pelea con el segundo, el que gana pelea con el tercero, y así sucesivamente. Después de cada pelea, el ganador recupera 4 de fuerza. Si hay empate, el siguiente robot de la lista ocupa el lugar vacío y espera rival. Devuelve el campeón, o None si no quedó ninguno.

#Para pensar: si después de crear los robots escribo RobotLucha.fuerzaMaxima=20, ¿qué robots cambian? ¿Y si escribo r1.fuerzaMaxima=20?
class RobotLucha:
    fuerzaMaxima = 10
    bonus = 3
    ventajas = {"fuego": "planta", "planta": "agua", "agua": "fuego"}

    def __init__(self, nombre, tipo, fuerza):
        self.nombre = nombre
        self.tipo = tipo
        self.vivo = True
        self.victorias = 0

        if fuerza < 1:
            self.fuerza = 1
        elif fuerza > self.fuerzaMaxima:
            self.fuerza = self.fuerzaMaxima
        else:
            self.fuerza = fuerza

    def agregarFuerza(self, valor):
        if not self.vivo:
            return

        self.fuerza += valor
        if self.fuerza > self.fuerzaMaxima:
            self.fuerza = self.fuerzaMaxima

    def poder(self, otroRobot):
        if self.ventajas[self.tipo] == otroRobot.tipo:
            return self.fuerza + self.bonus
        else:
            return self.fuerza

    def luchar(self, otroRobot):
        if not self.vivo or not otroRobot.vivo or self is otroRobot:
            return None

        mi_poder = self.poder(otroRobot)
        poder_del_otro = otroRobot.poder(self)

        if mi_poder > poder_del_otro:
            self.fuerza -= poder_del_otro
            if self.fuerza < 1:
                self.fuerza = 1

            self.victorias += 1
            otroRobot.vivo = False
            return self

        elif poder_del_otro > mi_poder:
            otroRobot.fuerza -= mi_poder
            if otroRobot.fuerza < 1:
                otroRobot.fuerza = 1

            otroRobot.victorias += 1
            self.vivo = False
            return otroRobot

        else:
            self.vivo = False
            otroRobot.vivo = False
            return None


def torneo(robots):
    campeon = None

    for robot in robots:
        if not robot.vivo:
            continue

        if campeon is None:
            campeon = robot
        else:
            ganador = campeon.luchar(robot)

            if ganador is None:
                campeon = None
            else:
                ganador.agregarFuerza(4)
                campeon = ganador

    return campeon

#no se si al codigo hay que probarlo pero te dejo la parte del codigo que use para probar si funcionaba 
#r1 = RobotLucha("Rayo", "fuego", 8)
#r2 = RobotLucha("Hoja", "planta", 6)
#print("Poder de Rayo:", r1.poder(r2))
#campeon = torneo([r1, r2])
#if campeon is None:
   # print("No hubo campeón")
#else:
    #print("Campeón:", campeon.nombre)
    #print("Fuerza:", campeon.fuerza)
    #print("Victorias:", campeon.victorias)
    #print("Hoja sigue vivo:", r2.vivo)