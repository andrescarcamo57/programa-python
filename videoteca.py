# Problema 4: Videoteca Digital - Andrés Julián Cárcamo López
# Grupo 213022_136

catálogo = [
    ["Todo a la vez en todas partes", 2022, 8.0, "Comedia / Acción"],
    ["Avatar: El camino del agua", 2022, 7.5, "Ciencia ficción / Aventura"],
    ["Oppenheimer", 2023, 8.3, "Drama / Biográfico"],
    ["La sociedad de la nieve", 2023, 7.9, "Drama / Supervivencia"],
    ["Duna: Parte Dos", 2024, 8.5, "Ciencia ficción / Aventura"],
    ["Parásitos", 2019, 8.5, "Suspenso / Comedia negra"],
    ["Spider-Man: Cruzando el Multiverso", 2023, 8.4, "Animación / Acción"],
]

calificación_mínima = 8.0
año_mínimo = 2022


def contar(matriz, calificación_mínima, año_mínimo):
    total = 0
    for título, año, calificación, género in matriz:
        if calificación >= calificación_mínima and año >= año_mínimo:
            total += 1
            print("Cumple:", título, "-", año, "(", calificación, ")")
    return total


print("Total que cumplen ambos criterios:",
      contar(catálogo, calificación_mínima, año_mínimo))
