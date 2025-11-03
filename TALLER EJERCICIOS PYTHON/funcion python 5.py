# ==============================
# FUNCIONES
# ==============================

def crear():
    radio = float(input("Ingrese el radio del circulo: "))
    print("Datos guardados correctamente.\n")
    return radio

def leer(radio):
    if radio is None:
        print(" No hay datos registrados.\n")
    else:
        area = 3.1416*(radio**2)
        print(f"el radio es: {radio}")
        print(f"el area es: {area}\n")

def actualizar(radio):
    if radio is None:
        print(" No hay datos para actualizar.\n")
        return radio
    
    print("\n¿Qué desea actualizar?")
    print("1. radio")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        base = float(input("Ingrese el nuevo radio: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return radio

def eliminar():
    print(" Datos eliminados.\n")
    return None

# ==============================
# MENÚ PRINCIPAL
# ==============================

radio = None


while True:
    print("===== MENÚ AREA CIRCULO =====")
    print("1. Crear radio")
    print("2. Mostrar area (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        radio = crear()
    elif opcion == "2":
        leer(radio)
    elif opcion == "3":
       radio = actualizar(radio)
    elif opcion == "4":
        radio = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")