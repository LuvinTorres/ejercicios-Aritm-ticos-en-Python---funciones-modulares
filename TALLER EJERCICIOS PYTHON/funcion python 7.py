# ==============================
# FUNCIONES
# ==============================

def crear():
    celsius = float(input("Ingrese la temperatura actual: (celsius) "))
    print("Datos guardados correctamente.\n")
    return celsius

def leer(celsius):
    if celsius is None:
        print(" No hay datos registrados.\n")
    else:
        farenheit = (celsius*9/5)+32
        print(f"La temperatura en celsius: {celsius}")
        print(f"la temperatura convertida a farenheit es: {farenheit}\n")

def actualizar(celsius):
    if celsius is None:
        print(" No hay datos para actualizar.\n")
        return celsius
    
    print("\n¿Qué desea actualizar?")
    print("1. celsius")
    
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        celsius = float(input("Ingrese la nueva temperatura en celsius: "))
    
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return celsius

def eliminar():
    print(" Datos eliminados.\n")
    return None

# ==============================
# MENÚ PRINCIPAL
# ==============================

celsius = None


while True:
    print("===== MENÚ TEMPERATURA =====")
    print("1. Crear temperatura ")
    print("2. Mostrar temperatura en farenheit (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        celsius = crear()
    elif opcion == "2":
        leer(celsius)
    elif opcion == "3":
        celsius = actualizar(celsius)
    elif opcion == "4":
        celsius = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")