# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Scarlet Witch"],
    "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
    "Tierra-Arácnida": ["Spider-Man", "Miles Morales"]

}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


# FUNCIÓN ORIGINAL (CORRECTA)
# Esta función devuelve el número real de héroes.
# Se ha comentado temporalmente para introducir el error de Ultron.

def contar_heroes(universo):
    """Cuenta los héroes de un universo."""
    return len(obtener_heroes(universo))


# FUNCIÓN MODIFICADA POR ULTRON (INCORRECTA)
# El +1 provoca un error lógico al contar los héroes.
# Las pruebas unitarias deben detectar este fallo.

#def contar_heroes(universo):
    #"""Cuenta los héroes de un universo."""
    #return len(obtener_heroes(universo)) + 1


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""

    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")




### Mision final - desarrollar nueva funcion

# thor - cuenta el numero de heroes en cada universo. usa len para contar, y sigue el formato diccionario[clave]. 
# Se guardan los resultados en un diccionario resultados porque es mas facil a la hora de probar las pruebas unitarias.
def contar_total_heroes_cada_universo():
    resultados = {}
    for planeta in universos:
        # usamos un bucle, coge el nombre de cada planeta y cuantos heroes estan
        resultados[planeta] = len(universos[planeta])
    return resultados
