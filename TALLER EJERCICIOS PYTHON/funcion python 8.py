# ==============================
# FUNCIONES
# ==============================

def crear():
    dolares = float(input(" cuantos dolares tiene?: "))
    tasa = float(input("Ingrese la tasa de cambio "))
    print("Datos guardados correctamente.\n")
    return dolares, tasa

def leer(dolares, tasa):
    if dolares is None or tasa is None: 
        print(" No hay datos registrados.\n")
    else:
        euro = dolares * tasa
        print(f"dolares: {dolares}")
        print(f"tasa de cambio: {tasa}")
        print(f"convertidos a euros es: {euro}\n")

def actualizar(dolares, tasa):
    if dolares is None or tasa is None:
        print(" No hay datos para actualizar.\n")
        return dolares, tasa
    
    print("\n¿Qué desea actualizar?")
    print("1. dolares")
    print("2. tasa de cambio")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        dolares = float(input("Ingrese un nuevo valor para dolares: "))
    elif opcion =="2":
        tasa=  float(input("Ingrese un nuevo valor para la tasa de cambio: "))
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return dolares, tasa

def eliminar():
    print(" Datos eliminados.\n")
    return None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

dolares = None
tasa= None


while True:
    print("===== MENÚ CONVERSION MONEDA =====")
    print("1. Crear valor del dolar ")
    print("2. Mostrar conversion a euro (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
        dolares, tasa = crear()
    elif opcion == "2":
        leer(dolares, tasa)
    elif opcion == "3":
        dolares, tasa = actualizar(dolares, tasa)
    elif opcion == "4":
        dolares, tasa = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")