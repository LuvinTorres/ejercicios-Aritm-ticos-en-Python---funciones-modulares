# ==============================
# FUNCIONES
# ==============================

def crear():
    kilometros = float(input(" cuantos kilometros recorrio?: "))
    print("Datos guardados correctamente.\n")
    return kilometros

def leer(kilometros):
    if kilometros is None : 
        print(" No hay datos registrados.\n")
    else:
        millas = kilometros * 0.621371
        print(f"kilometros: {kilometros}")
        print(f"valor para convertir: 0.621371 ")
        print(f"convertido a millas es: {millas}\n")

def actualizar(kilometros):
    if kilometros is None :
        print(" No hay datos para actualizar.\n")
        return kilometros
    
    print("\n¿Qué desea actualizar?")
    print("1. kilometros")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        kilometros = float(input("Ingrese un nuevo recorrido en kilometros: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return kilometros

def eliminar():
    print(" Datos eliminados.\n")
    return None

# ==============================
# MENÚ PRINCIPAL
# ==============================

kilometros = None



while True:
    print("===== MENÚ CONVERSION MILLAS =====")
    print("1. Crear valor para km ")
    print("2. Mostrar conversion a millas (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        kilometros = crear()
    elif opcion == "2":
        leer(kilometros)
    elif opcion == "3":
        kilometros= actualizar(kilometros)
    elif opcion == "4":
        kilometros = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")