def crear():
    lado = float(input("cuanto mide el lado del hexagono? "))
    print("Datos guardados correctamente.\n")
    return lado

def leer(lado):
    
    if lado is None:
        print(" No hay datos registrados.\n")
    else:
        area = (3*1.732/2)*(lado**2)
        print(f"lado: {lado}")
        print(f"valor de la raiz cubica de 3: 1.732")
        print(f"el area del hexagono es: {area}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

lado = None


while True:
    print("===== MENÚ HEXAGONO =====")
    print("1. Crear dato lado del hexagono")
    print("2. Mostrar area del hexagono (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       lado= crear()
    elif opcion == "2":
        leer(lado)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")