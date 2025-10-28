# Programa modular: Conversión de litros a galones
# =============================================

# --- Función para convertir litros a galones ---
def litros_a_galones(litros):
    """
    Convierte litros a galones.
    Fórmula: galones = litros / 3.78541
    """
    return litros / 3.78541

# --- Función principal ---
def convertir(litros):
    """
    Función principal que recibe los litros y devuelve su equivalente en galones.
    """
    return litros_a_galones(litros)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para convertir litros a galones o salir.
    """
    while True:
        print("\n=== CONVERSOR DE LITROS A GALONES ===")
        print("1. Convertir litros a galones")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el conversor. ¡Hasta pronto!")
                break

            elif opcion == 1:
                litros = float(input("Ingrese la cantidad de litros: "))
                if litros < 0:
                    print("⚠️ La cantidad de litros no puede ser negativa.")
                else:
                    galones = convertir(litros)
                    print(f"{litros:.2f} litros equivalen a {galones:.4f} galones.")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print(" ⚠️Error: Debe ingresar un número válido.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()