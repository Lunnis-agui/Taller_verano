#20. Clasificación de triángulos

#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#- No forman un triángulo válido.
#- Forman un triángulo isósceles.
#- Forman un triángulo escaleno.
#Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

# Pedimos las longitudes de los tres lados.
lado1 = float(input(" Ingresá el primer lado: "))
lado2 = float(input("Ingresá el segundo lado: "))
lado3 = float(input("Ingresá el tercer lado: "))

if (lado1 <= 0 or lado2 <= 0 or lado3 <= 0 or # comprobamos que todos los lados sean positivos y cumplan la desigualdad triangular.
        lado1 >= lado2 + lado3 or lado2 >= lado1 + lado3 or lado3 >= lado1 + lado2):
    print("No forman un triángulo válido.") # si la condición falla, no se puede formar un triángulo
elif lado1 == lado2 and lado2 == lado3: # tres lados son iguales, el triángulo es equilátero.
    print("Triángulo equilátero.")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3: # dos lados iguales, el triángulo es isósceles.
    print("Triángulo isósceles.")
else: # no hay lados iguales, el triángulo es escaleno.
    print("Triángulo escaleno.")

# Esta parte del ejercicio se me complicó bastante, especialmente al construir
# las condiciones y entender cómo organizar las distintas posibilidades.
# Charlie me explicó el funcionamiento de "elif", ya que no tenía del todo claro
# cómo se utilizaba ni cuál era su diferencia con "if" y "else".
# Con su explicación pude comprender mejor cómo evaluar varias condiciones
# de manera ordenada sin tener que utilizar varios if independientes. Ademas de que charlie me ayudo a ordenar un poco el codigo porque el mio era un desastre.

# Martu: Muy bien resuelto! Quizás, lo más complejo del ejercicio es la condición inicial (es la que más datos toma), por eso es importante entender
# el uso del "elif" y también de entender la anidación de condiciones. Por ejemplo, ¿cómo simplificarías la condición inicial para que sea más clara 
# y fácil de leer? Te lo dejo como TODO :)