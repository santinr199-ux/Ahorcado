# FUNCIÓN: menú modo
def menu_modo():
    print("")
    print("¡Bienvenido al Juego del ahorcado!\nSeleccione un modo de juego: ")
    print("1. Jugar solo \n2. Jugar con amigo")
    modo = (input("MODO: "))
    # Ciclo: repetir menú hasta elegir un modo válido
    while modo not in ['1','2']:
        print("")
        print("¡Modo no valido, intente de nuevo!")
        print("")
        print("Seleccione un modo de juego: ")
        print("1. Jugar solo \n2. Jugar con amigo")
        modo = (input("MODO: "))
    return modo


# FUNCIÓN: menú tema
def menu_tema():
    print("")
    # Función interna: mostrar lista de temas
    def lista_op():
        print("Seleccione el tema de la palabra:")
        print("1. Animales")
        print("2. Paises")
        print("3. Deportes")
        print("4. Comida")
        print("5. Cualquiera")

    lista_op()
    opcion = input("TEMA: ")
    # Ciclo: repetir menú hasta elegir un tema válido
    while opcion not in ['1', '2', '3', '4', '5']:
        print("")
        print("¡Opcion no valida, intente de nuevo!")
        print("")
        lista_op()
        opcion = input("TEMA: ")
    return opcion

# FUNCIÓN: menú repetir
def menu_repetir():
    print("")
    print("¿Qué desea hacer?")
    print("1. Volver a jugar\n2. Salir del juego")
    jugar = input("OPCION: ")
    # Ciclo: repetir menú hasta elegir una opción válida
    while jugar not in ['1', '2']:
        print("")
        print("¡Opcion no valida, intente de nuevo!")
        print("")
        print("¿Qué desea hacer?")
        print("1. Volver a jugar\n2. Salir del juego")
        jugar = input("OPCION: ")
    return jugar
