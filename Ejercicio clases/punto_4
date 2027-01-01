
# 4) Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False, arranca en True).
# Crear el constructor que recibe la fuerza.
# Crear un método agregarFuerza(valor), que aumenta la fuerza en ese valor, no superando 10.
# Crear el método de instancia luchar(otroRobot), que recibe otro robot y devuelve True o False si ganó el robot que recibió el método,
# y disminuye su fuerza en el valor de fuerza que tenía el otro robot.
# El robot que pierde pasa su atributo vivo a False.
class RobotLucha:
    def __init__(self, fuerza):
        self.fuerza = fuerza
        self.vivo = True

    def agregarFuerza(self, valor):
        self.fuerza += valor
        if self.fuerza > 10:
            self.fuerza = 10

    def luchar(self, otroRobot):
        if self.fuerza > otroRobot.fuerza:
            self.fuerza -= otroRobot.fuerza
            otroRobot.vivo = False
            return True
        else:
            self.vivo = False
            return False


r1 = RobotLucha(8)
r2 = RobotLucha(8)

print(r1.fuerza)       
print(r2.fuerza)       
print(r1.luchar(r2))  
print(r1.fuerza)       
print(r2.vivo)     
print(r1.vivo)

# Martu: Muy bien!! Te recomiendo hacer que la fuerza se reduzca también en caso de perder.