def crear():
    longitud = float(input("Ingrese la longitud del prisma: "))
    ancho = float(input("Ingrese el ancho del prisma: "))
    altura = float(input("Ingrese la altura del prisma: "))
    print("Datos guardados correctamente.\n")
    return longitud, ancho, altura

def leer(longitud, ancho, altura):
    if longitud is None or ancho is None or altura is None:
        print(" No hay datos registrados.\n")
    else:
        volumen = (longitud*ancho*altura)
        print(f"La longitud es: {longitud}")
        print(f"el ancho es: {ancho}")
        print(f"La altura es: {altura}")
        print(f"El volumen del prisma es: {volumen}\n")

def actualizar(longitud, ancho, altura):
    if longitud is None or ancho is None or altura is None:
        print(" No hay datos para actualizar.\n")
        return longitud, ancho, altura

    
    print("\n¿Qué desea actualizar?")
    print("1.longitud")
    print("2.ancho")
    print("3.Altura")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        longitud = float(input("Ingrese la nueva longitud: "))
    elif opcion == "2":
        ancho = float(input("Ingrese el nuevo ancho: "))
    elif opcion == "3": 
        altura = float(input("Ingrese la nueva altura: "))   
    else:
        print("Opción no válida.")

    print(" Datos actualizados.\n")
    return  longitud, ancho, altura

def eliminar():
    print(" Datos eliminados.\n")
    return None, None, None

# ==============================
# MENÚ PRINCIPAL
# ==============================

longitud = None
ancho = None
altura = None

while True:
    print("===== MENÚ PRISMA =====")
    print("1. Crear longitud, ancho y altura")
    print("2. Mostrar volumen (Leer)")
    print("3. Actualizar datos")
    print("4. Eliminar datos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       longitud, ancho, altura= crear()
    elif opcion == "2":
        leer(longitud, ancho, altura)
    elif opcion == "3":
        longitud, ancho, altura = actualizar(longitud, ancho, altura)
    elif opcion == "4":
        longitud, ancho, altura = eliminar()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")