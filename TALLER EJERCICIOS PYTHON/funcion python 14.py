def crear():
    pulgadas = float(input("Ingrese el valor en pulgadas: "))
    print("Datos guardados correctamente.\n")
    return pulgadas

def leer(pulgadas):
    if pulgadas is None:
        print(" No hay datos registrados.\n")
    else:
        centimetros = pulgadas*2.54
        print(f"pulgadas: {pulgadas}")
        print(f"conversor a pulgadas: 2.54")
        print(f"convertido a centimetros: {centimetros}\n")

# ==============================
# MENÚ PRINCIPAL
# ==============================

pulgadas = None


while True:
    print("===== MENÚ PULGADAS Y CENTIMETROS =====")
    print("1. Crear dato en pulgadas")
    print("2. Mostrar en centimetros (Leer)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    print()

    if opcion == "1":
       pulgadas= crear()
    elif opcion == "2":
        leer(pulgadas)
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print(" Opción no válida.\n")