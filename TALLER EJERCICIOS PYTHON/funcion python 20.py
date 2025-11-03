def crear():
    litros = float(input("ingrese el valor en litros: "))
    print("Datos guardados correctamente.\n")
    return litros

def leer(litros):
    
    if litros is None:
        print(" No hay datos registrados.\n")
    else:
        galon = litros* 0.264172
        print(f"litros: {litros}")
        print(f"conversor : 0.264172")
        print(f"en galones es: {galon}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

litros = None


while True:
    print("===== MENÚ LITROS A GALON =====")
    print("1. Crear valor en litros")
    print("2. Mostrar en galones (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       litros= crear()
    elif opcion == "2":
        leer(litros)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")