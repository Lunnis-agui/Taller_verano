#12. Dada una cadena, generar una nueva cadena colocando primero los caracteres de las posiciones pares y luego los de las posiciones impares.
#A partir de la cadena cifrada, reconstruir la cadena original. Debe funcionar tanto para cadenas de longitud par como impar.
#Ejemplo: "ABCDEFG" → "ACEGBDF" → "ABCDEFG"

cad = "holaa"

par = cad[::2]
impar = cad[1::2]

cif = par + impar
print("Cadena cifrada:", cif)

mit = len(par)
par_rec = cif[:mit]
impar_rec = cif[mit:]

orig = ""

for i in range(len(impar_rec)):
    orig += par_rec[i] + impar_rec[i]

if len(par_rec) > len(impar_rec):
    orig += par_rec[-1]

print("Cadena original:", orig)

# Martu: Perfecto! :)