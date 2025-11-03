def crear():
       
    numero1 = int(input("ingrese un numero: "))
    numero2 = int(input("Ingrese otro numero: "))
    print("Datos guardados correctamente.\n")
    return numero1, numero2

def leer(numero1, numero2):
    if numero1 is None or numero2 is None:
        print(" No hay datos registrados.\n")
    elif numero2 > numero1:
        print("error, el numero 2 debe ser mayor")   
    else:
        resta =numero1-numero2
        
        print(f"numero 1: {numero1}")
        print(f"numero 2: {numero2}")
        print(f"la resta es: {resta}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

numero1 = None
numero2 = None

while True:
    print("===== MENÚ RESTA =====")
    print("1. Crear numeros")
    print("2. Mostrar suma (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       numero1, numero2= crear()
    elif opcion == "2":
        leer(numero1, numero2)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")