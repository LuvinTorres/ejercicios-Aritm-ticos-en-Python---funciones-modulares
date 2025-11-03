def crear():
    longitud = float(input("Ingrese la longitud del prisma triangular: "))
    ancho = float(input("Ingrese el ancho del prisma triangular: "))
    altura = float(input("Ingrese la altura del prisma triangular: "))
    print("Datos guardados correctamente.\n")
    return longitud, ancho, altura

def leer(longitud, ancho, altura):
    if longitud is None or ancho is None or altura is None:
        print(" No hay datos registrados.\n")
    else:
        volumen = (1/2)/longitud*ancho*altura
        print(f"La longitud es: {longitud}")
        print(f"el ancho es: {ancho}")
        print(f"La altura es: {altura}")
        print(f"El volumen del prisma triangular es: {volumen} cm3\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

longitud = None
ancho = None
altura = None

while True:
    print("===== MENÚ PRISMA TRIANGULAR =====")
    print("1. Crear longitud, ancho y altura")
    print("2. Mostrar volumen del prisma (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       longitud, ancho, altura= crear()
    elif opcion == "2":
        leer(longitud, ancho, altura)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")