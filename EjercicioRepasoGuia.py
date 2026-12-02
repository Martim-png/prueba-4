canciones = []

def menu():
    print("\n ========== MENÚ PRINCIPAL ==========")
    print("1. Mostrar canciones")
    print("2. Actualizar populares")
    print("3. Eliminar cancion")
    print("4. Buscar cancion")
    print("5. Agregar cancion")
    print("6. Salir")

def opcion():
    opcion = 0
    while (opcion < 1 or opcion > 6):
        try:
            opcion = int(input("Ingrese una opcion (1-6): "))
        except:
            print("Error: Ingrese un numero valido.")
    return opcion

def mostrar_canciones(canciones):
    actualizar_populares(canciones)
    if len(canciones) == 0:
        print("No hay canciones en la lista.")
    else:
        print("=== LISTA DE CANCIONES ===")
        for cancion in canciones:
            print("nombre: ", cancion["nombre"])
            print("Duracion (min): ", cancion["minutos"])
            print("Descargas: ", cancion["descargas"])
            print("Popular: ", cancion["popular"])
            print("--------------------------------------")

def actualizar_populares(canciones):
    if len(canciones) == 0:
        print("No hay canciones en la lista")
    else:
        for cancion in canciones:
            if cancion["descargas"] > 500:
                cancion["popular"] = True
            else:
                cancion["popular"] = False


def eliminar_cancion(canciones):
    nombre = input("Ingrese el nombre de la cancion a eliminar: ")
    posicion = buscar_cancion(canciones,nombre)
    if posicion != -1:
        canciones.pop(posicion)
        print("Canción eliminada correctamente.")
    else:
        print("La canción no se encuentra en la playlist")
        
    
def buscar_cancion(canciones, nombre):
    posicion = 0
    for cancion in canciones:
       if cancion["nombre"] == nombre:
            return posicion
       posicion += 1
    return -1

def validar_nombre(nombre):
    if nombre.strip() == "":
        print("Error: El nombre de la canción no puede estar vacío.")
        return False
    elif len(nombre) < 2:
        print("Error: El nombre de la canción debe tener al menos 2 caracteres.")
        return False
    return True

def validar_minutos(minutos):
    if minutos < 2:
        return False
    return True

def validar_descargas(descargas):
    if descargas <= 0:
        return False
    return True

def agregar_canciones(canciones):
    minutos = 0
    descargas = -1

    nombre = input("Igrese el nombre de la cancion: ")
    while not validar_nombre(nombre):
        nombre = input("Ingrese el nombre de la cancion: ")

    while not validar_minutos(minutos):
        try:
            minutos = int(input("Ingrese la duración en minutos: "))
        except:
            print("Error: Ingrese un número válido.")
            minutos = 0
        else:
            if not validar_minutos(minutos):
                print("Error: La duración de la canción debe ser de a menos 2 minutos.")
    
    while not validar_descargas(descargas):
        try:
            descargas = int(input("Ingrese la cantidad de descargas: "))
        except:
            print("Error: Ingrese un número válido.")
            descargas = 0
        else:
            if not validar_descargas(descargas):
                print("Error: La cantidad de descargas debe ser mayor a 0.")

    posicion = buscar_cancion(canciones, nombre)
    if posicion != -1:
        print("Error: La canción ya existe en la playlist.")
    else:
        cancion = {
            "nombre": nombre,
            "minutos": minutos,
            "descargas": descargas,
            "popular": False
        }
        canciones.append(cancion)

opcion_menu = 0
while opcion_menu != 6:
    menu()
    opcion_menu = opcion()
    
    match opcion_menu:

        case 1:
            mostrar_canciones(canciones)
        case 2:
            actualizar_populares(canciones)
        case 3:
            eliminar_cancion(canciones)
        case 4:
            nombre = input("Ingrese el nombre de la cancion a buscar: ")
            posicion = buscar_cancion(canciones, nombre)
            if posicion != -1:
                print("Canción encontrada en la posición:", posicion + 1)
            else:
                print("La canción no se encuentra en la playlist.")
        case 5:
            agregar_canciones(canciones)

        case 6:
            print("Gracias por usar el gestor de playlist. ¡Hasta luego!")