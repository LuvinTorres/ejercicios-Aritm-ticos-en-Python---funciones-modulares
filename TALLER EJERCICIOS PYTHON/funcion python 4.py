# ==============================
# FUNCIONES
# ==============================

def crear():
    base = float(input("Ingrese el radio de la base: "))
    altura = float(input("Ingrese la altura: "))
    print("Datos guardados correctamente.\n")
    return base, altura

def leer(base, altura):
    if base is None or altura is None:
        print(" No hay datos registrados.\n")
    else:
        volumen = 3.1415*(base**2)*altura
        print(f"La base es: {base}")
        print(f"La altura es: {altura}")
        print(f"El volumen del cilindro es: {volumen}\n")

def actualizar(base, altura):
    if base is None or altura is None:
        print(" No hay datos para actualizar.\n")
        return base, altura
    
    print("\n¿Qué desea actualizar?")
    print("1. radio de la Base")
    print("2. Altura")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        base = float(input("Ingrese el nuevo radio de la base: "))
    elif opcion == "2":
        altura = float(input("Ingrese la nueva altura: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return base, altura

def eliminar():
    print(" Datos eliminados.\n")
    return None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

base = None
altura = None

while True:
    print("===== MENÚ CILINDRO =====")
    print("1. Crear radio de la base y altura")
    print("2. Mostrar volumen (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        base, altura = crear()
    elif opcion == "2":
        leer(base, altura)
    elif opcion == "3":
        base, altura = actualizar(base, altura)
    elif opcion == "4":
        base, altura = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")
 