#14. Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#- Cuántas personas distintas participaron en total.
#- Cuántas participaron en ambas competencias.
#- Cuántas participaron en una sola competencia.
#Ejemplo:
#soccer = ["Ana", "Juan", "Pedro", "Ana"]
#rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
#Resultado: 5 en total, 2 en ambas y 3 en una sola.

natacion = ["Iron Man", "Thor", "Hulk", "Iron Man", "Black Widow"]
atletismo = ["Hulk", "Loki", "Captain America", "Hawkeye"]

set_nat = set(natacion)
set_atl = set(atletismo)

tot = set_nat | set_atl
amb = set_nat & set_atl
una = set_nat ^ set_atl

print("Participantes distintos en total:", len(tot))
print("Participantes en ambas competencias:", len(amb))
print("Participantes en una sola competencia:", len(una))

# Martu: Excelente!!!!