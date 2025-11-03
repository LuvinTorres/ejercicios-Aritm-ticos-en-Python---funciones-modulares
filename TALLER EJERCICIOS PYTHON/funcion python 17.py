def crear():
    libras = float(input("Ingrese el peso en libras: "))
    print("Datos guardados correctamente.\n")
    return libras

def leer(libras):
    if libras is None:
        print(" No hay datos registrados.\n")
    else:
        kilogramo = libras*0.4536
        print(f"libras: {libras}")
        print(f"conversor a kilogramos: 0.4536")
        print(f"el peso en kilogramos es: {kilogramo}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

libras = None


while True:
    print("===== MENÚ CONVERSION A KILOS =====")
    print("1. Crear peso en libras")
    print("2. Mostrar conversion a kilogramos (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       libras= crear()
    elif opcion == "2":
        leer(libras)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")