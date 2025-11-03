def crear():
   
    base = float(input("Ingrese la base en cm del paralelogramo: "))
    altura = float(input("Ingrese la altura del paralelogramo: "))
    print("Datos guardados correctamente.\n")
    return base, altura

def leer(base, altura):
    if base is None or altura is None:
        print(" No hay datos registrados.\n")
    else:
        area =base*altura
        
        print(f"la base es: {base}")
        print(f"La altura es: {altura}")
        print(f"El area del paralelogramo es: {area}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

base = None
altura = None

while True:
    print("===== MENÚ PARALELOGRAMO =====")
    print("1. Crear base y altura")
    print("2. Mostrar area (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       base, altura= crear()
    elif opcion == "2":
        leer(base, altura)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")