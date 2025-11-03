# ==============================
# FUNCIONES
# ==============================

def crear():
    longitud = float(input("Ingrese la longitud del rectangulo: "))
    ancho = float(input("Ingrese la longitud del rectangulo: "))
    print("Datos guardados correctamente.\n")
    return longitud, ancho

def leer(longitud, ancho):
    if longitud is None or ancho is None:
        print(" No hay datos registrados.\n")
    else:
        area = (longitud * ancho) 
        print(f"La base es: {longitud}")
        print(f"La altura es: {ancho}")
        print(f"El área de la esfera es: {area}\n")

def actualizar(longitud,ancho):
    if longitud is None or ancho is None:
        print(" No hay datos para actualizar.\n")
        return longitud, ancho
    
    print("\n¿Qué desea actualizar?")
    print("1. Base")
    print("2. Altura")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        longitud = float(input("Ingrese la nueva longitud: "))
    elif opcion == "2":
        ancho = float(input("Ingrese el nuevo valor del ancho: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return longitud,ancho

def eliminar():
    print(" Datos eliminados.\n")
    return None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

longitud = None
ancho = None

while True:
    print("===== MENÚ RECTANGULO =====")
    print("1. Crear longitud y ancho")
    print("2. Mostrar área (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        longitud,ancho = crear()
    elif opcion == "2":
        leer(longitud,ancho)
    elif opcion == "3":
        longitud,ancho = actualizar(longitud,ancho)
    elif opcion == "4":
        longitud,ancho = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")