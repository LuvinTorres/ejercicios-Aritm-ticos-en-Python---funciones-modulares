def crear():
    longitud = float(input("Ingrese la longitud del rectangulo: "))
    ancho = float(input("Ingrese el ancho del rectangulo: "))
    print("Datos guardados correctamente.\n")
    return longitud, ancho

def leer(longitud, ancho):
    if longitud is None or ancho is None:
        print(" No hay datos registrados.\n")
    else:
        area =longitud*ancho
        print(f"La longitud es: {longitud}")
        print(f"el ancho es: {ancho}")
        print(f"El area del rectangulo es: {area} \n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

longitud = None
ancho = None


while True:
    print("===== MENÚ RECTANGULO =====")
    print("1. Crear longitud, ancho")
    print("2. Mostrar area (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       longitud, ancho= crear()
    elif opcion == "2":
        leer(longitud, ancho)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")