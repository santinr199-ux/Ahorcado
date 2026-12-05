import random

# DIBUJOS DEL AHORCADO (se muestran en el Diagrama 2)
dibujo6 = """
  +---+
  |   |
      |
      |
      |
      |
=========
"""

dibujo5 = """
  +---+
  |   |
  O   |
      |
      |
      |
=========
"""

dibujo4 = """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
"""

dibujo3 = """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
"""

dibujo2 = """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
"""

dibujo1 = """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
"""

dibujo0 = """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""

# BANCO DE PALABRAS (de aquí se extrae la palabra en el Diagrama 1)
animales = ["perro", "gato", "leon", "tigre", "conejo"]
paises = ["ecuador", "colombia", "argentina", "brasil", "mexico"]
deportes = ["futbol", "tenis", "natacion", "basquet", "voleibol"]
comida = ["pizza", "hamburguesa", "ensalada", "sopa", "arroz"]

jugar = 1

# INICIO

while jugar == 1:
    # DIAGRAMA 1: Modo de juego
    print("")
    print("¡Bienvenido al Juego del ahorcado!")
    print("Seleccione una opcion para jugar: ")
    print("1. Jugar solo\n2. Jugar con amigo")
    modo = int(input("MODO: "))

    # DIAGRAMA 1: ¿Modo válido (1 o 2)?
    while modo != 1 and modo != 2:
        print("")
        print("Opcion no valida, intente de nuevo")
        modo = int(input("MODO: "))
    

    # DIAGRAMA 1: 1. Jugar solo
    if modo == 1:
        # DIAGRAMA 1: Mostrar menú de palabras
        print("")
        print("Seleccione el tema de la palabra:")
        print("1. Animales")
        print("2. Paises")
        print("3. Deportes")
        print("4. Comida")
        print("5. Cualquiera")
        opcion = int(input("TEMA SELECTO: "))

        # DIAGRAMA 1: ¿Tema válido (1 a 5)?
        while opcion not in [1, 2, 3, 4, 5]:
            print("")
            print("Opcion no valida, intente de nuevo")
            opcion = int(input("TEMA SELECTO: "))

        # DIAGRAMA 1: Elegir opción (por tema OP1-4)
        if opcion == 1:
            palabra = random.choice(animales)
        elif opcion == 2:
            palabra = random.choice(paises)
        elif opcion == 3:
            palabra = random.choice(deportes)
        elif opcion == 4:
            palabra = random.choice(comida)
        # DIAGRAMA 1: Cualquiera (OP5)
        elif opcion == 5:
            cualquiera = animales + paises + deportes + comida
            palabra = random.choice(cualquiera)
    # DIAGRAMA 1: 2. Jugar con amigo
    elif modo == 2:
        # DIAGRAMA 1: Ingresar palabra
        palabra = input("Ingrese la palabra secreta: ")

    # DIAGRAMA 2: Iniciar partida con 6 vidas
    vidas = 6
    palabra_oculta = ["_"] * len(palabra)

    # DIAGRAMA 2: ¿Quedan vidas?
    while vidas > 0:
        # DIAGRAMA 2: Mostrar el dibujo del ahorcado y espacios de la palabra
        print("")
        print("VIDAS:", vidas)
        if vidas == 6:
            print(dibujo6)
        elif vidas == 5:
            print(dibujo5)
        elif vidas == 4:
            print(dibujo4)
        elif vidas == 3:
            print(dibujo3)
        elif vidas == 2:
            print(dibujo2)
        elif vidas == 1:
            print(dibujo1)

        print(" ".join(palabra_oculta))
        print("")

        # DIAGRAMA 2: Ingresar letra / ¿Es una sola letra?
        letra = input("Ingrese una letra: ")
        while len(letra) != 1:
            print("Escriba solo una letra")
            print("")
            letra = input("Ingrese una letra: ")

        # DIAGRAMA 2: ¿Pertenece a la palabra?
        if letra in palabra:
            # Sí: Revelar posición
            for i in range(len(palabra)):
                if palabra[i] == letra:
                    palabra_oculta[i] = letra
        else:
            # No: Quitar una vida
            vidas -= 1

        # DIAGRAMA 2: ¿Palabra completa? Sí: mensaje de victoria
        if "_" not in palabra_oculta:
            print("")
            
            print("¡Has ganado!\nLa palabra era:", palabra)
            break
    # DIAGRAMA 2: ¿Quedan vidas? No: mensaje de derrota y palabra secreta
    else:
        print("")
        print(dibujo0)
        print("¡Perdiste!\n la palabra era:", palabra)

    # DIAGRAMA 3: Elegir opción (1. Volver a jugar / 2. Salir del juego)
    print("")
    print("1. Volver a jugar\n2. Salir del juego")
    jugar = int(input("Opcion: "))
    # DIAGRAMA 3: ¿Opción válida (1 o 2)?
    while jugar != 1 and jugar != 2:
        jugar = int(input("Ingrese una opcion valida: "))
    

# DIAGRAMA 3: Mostrar mensaje "Gracias por jugar" / FIN
print("Gracias por jugar")
