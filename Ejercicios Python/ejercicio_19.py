#19. El desafío de Collatz
#Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
#- Si es par, dividirlo por 2.
#- Si es impar, multiplicarlo por 3 y sumarle 1.
#- Terminar cuando el número llegue a 1.
#Imprimir los valores obtenidos y la cantidad de operaciones realizadas
num = int(input(" ingresa" \
" un numero entero positivo: "))


while num <= 0: # Validamos que el número inicial sea positivo.
    print("el numero tiene que ser mayor que cero.")
    num = int(input("ingresa otro numero: "))

secuencia = [num]

ops = 0 # contador de operaciones.

while num != 1: # aplicamos las reglas hasta que el valor llegue a 1.
    if num % 2 == 0: # par, lo dividimos por dos.
        num = num // 2
    else:    #impar, lo multiplicamos por tres y sumamos uno
        num = num * 3 + 1

    secuencia.append(num)  # guardamos el valor 
    ops += 1   # Cuenta la operación que acabamos de realizar

print("secuencia:", " -> ".join(str(valor) for valor in secuencia))
print("cantidad de operaciones:", ops)

# Martu: Excelente!!!