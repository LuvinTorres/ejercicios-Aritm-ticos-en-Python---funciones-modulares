# ==============================
# FUNCIONES
# ==============================

def crear():
    lado_a = float(input("cuanto mide el lado a? "))
    lado_b = float(input("cuanto mide el lado b? "))
    print("Datos guardados correctamente.\n")
    return lado_a, lado_b

def leer(lado_a, lado_b):
    if lado_a is None or lado_b is None:
        print(" No hay datos registrados.\n")
    else:
        area = (lado_a * lado_b) 
        print(f"lado a: {lado_a}")
        print(f"lado b: {lado_b}")
        print(f"El área del cuadrado es: {area}\n")

def actualizar(lado_a, lado_b):
    if lado_a is None or lado_b is None:
        print(" No hay datos para actualizar.\n")
        return lado_a, lado_b
    
    print("\n¿Qué desea actualizar?")
    print("1. lado a")
    print("2. lado b")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        lado_a = float(input("nuevo valor para lado a: "))
    elif opcion == "2":
        lado_b = float(input("nuevo valor para lado b: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return lado_a, lado_b

def eliminar():
    print(" Datos eliminados.\n")
    return None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

lado_a = None
lado_b = None

while True:
    print("===== MENÚ CUADRADO =====")
    print("1. Crear lado a y lado b")
    print("2. Mostrar área (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        lado_a, lado_b = crear()
    elif opcion == "2":
        leer(lado_a, lado_b)
    elif opcion == "3":
        lado_a, lado_b = actualizar(lado_a, lado_b)
    elif opcion == "4":
        lado_a, lado_b = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")