# ==============================
# FUNCIONES
# ==============================

def crear():
    base_mayor = float(input("Ingrese la base mayor del trapecio: "))
    base_menor = float(input("Ingrese la base menor del trapecio: "))
    altura = float(input("Ingrese la altura del trapecio: "))
    print("Datos guardados correctamente.\n")
    return base_mayor, base_menor, altura

def leer(base_mayor, base_menor, altura):
    if base_mayor is None or base_menor is None or altura is None:
        print(" No hay datos registrados.\n")
    else:
        area = (base_mayor + base_menor)*altura/2
        print(f"La base mayor es: {base_mayor}")
        print(f"La base menor es: {base_menor}")
        print(f"La altura es: {altura}")
        print(f"El área de la esfera es: {area}\n")

def actualizar(base_mayor, base_menor, altura):
    if base_mayor is None or base_menor is None or altura is None:
        print(" No hay datos para actualizar.\n")
        return base_mayor, base_menor, altura
    
    print("\n¿Qué desea actualizar?")
    print("1. Base mayor")
    print("2. base menor")
    print("3. Altura")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        base_mayor = float(input("Ingrese la nueva base mayor: "))
    elif opcion == "2":
        base_menor = float(input("Ingrese la nueva base menor: "))
    elif opcion == "3": 
        altura = float(input("Ingrese la nueva altura: "))   
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return  base_mayor, base_menor, altura

def eliminar():
    print(" Datos eliminados.\n")
    return None, None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

base_mayor = None
base_menor = None
altura = None

while True:
    print("===== MENÚ TRAPECIO =====")
    print("1. Crear bases y altura")
    print("2. Mostrar área (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        base_mayor, base_menor, altura= crear()
    elif opcion == "2":
        leer(base_mayor, base_menor, altura)
    elif opcion == "3":
        base_mayor, base_menor, altura = actualizar(base_mayor, base_menor, altura)
    elif opcion == "4":
        base_mayor, base_menor, altura = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")