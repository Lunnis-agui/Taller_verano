#7 Dado un número M y una lista con varios diccionarios de la forma {"prod": "manzana", "pre":5.5}, devolver una lista con los M productos más caros.
#  2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300}]->[{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]
def masCaros(m, dics):
    copia = dics.copy()
    resultado = []

    for i in range(m):
        mas_caro = copia[0]

        for producto in copia:
            if producto["pre"] > mas_caro["pre"]:
                mas_caro = producto

        resultado.append(mas_caro)
        copia.remove(mas_caro)

    return resultado


productos = [
    {"prod": "pan", "pre": 100},
    {"prod": "arroz", "pre": 50},
    {"prod": "leche", "pre": 90},
    {"prod": "carne", "pre": 300}
]

print(masCaros(3, productos))

# Martu: Impecable!!