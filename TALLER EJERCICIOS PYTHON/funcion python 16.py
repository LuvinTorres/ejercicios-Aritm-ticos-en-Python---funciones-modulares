def crear():
    longitud = float(input("Ingrese la longitud del cubo: "))
    print("Datos guardados correctamente.\n")
    return longitud

def leer(longitud):
    if longitud is None:
        print(" No hay datos registrados.\n")
    else:
        volumen = longitud**3
        print(f"longitud: {longitud}")
        print(f"el volumen del cubo es: {volumen}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

longitud = None


while True:
    print("===== MENÚ VOLUMEN DEL CUBO =====")
    print("1. Crear longitud del cubo")
    print("2. Mostrar volumen del cubo (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       longitud= crear()
    elif opcion == "2":
        leer(longitud)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")