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

# ==============================
# MENÚ PRINCIPAL
# ==============================

kilometros = None



while True:
    print("===== MENÚ CONVERSION MILLAS =====")
    print("1. Crear valor para km ")
    print("2. Mostrar conversion a millas (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        kilometros = crear()
    elif opcion == "2":
        leer(kilometros)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")