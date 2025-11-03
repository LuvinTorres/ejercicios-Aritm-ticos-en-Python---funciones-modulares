# ==============================
# FUNCIONES
# ==============================

def crear():
    radio = float(input("Ingrese el radio de la esfera: "))
    print("Datos guardados correctamente.\n")
    return radio

def leer(radio):
    if radio is None:
        print(" No hay datos registrados.\n")
    else:
        volumen = (4/3)*3.1415 *(radio**3)
        print(f"el radio es: {radio}")
        print(f" el volumen es: {volumen}\n")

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
    print("===== MENÚ CALCULAR VOLUMEN =====")
    print("1. Crear radio")
    print("2. Mostrar volumen (Leer)")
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