
# =============================================
# Programa modular: Área de un hexágono regular
# =============================================

# --- Función para calcular el área ---
import math


def area_hexagono(lado):
    """
    Calcula el área de un hexágono regular dado el valor del lado.
    Fórmula: A = (3 * sqrt(3) / 2) * lado^2
    """
    return (3 * math.sqrt(3) / 2) * (lado ** 2)

# --- Función principal ---
def calcular_area(lado):
    """
    Función principal que recibe el lado del hexágono y devuelve su área.
    """
    return area_hexagono(lado)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para calcular el área del hexágono o salir.
    """
    while True:
        print("\n=== CÁLCULO DEL ÁREA DE UN HEXÁGONO REGULAR ===")
        print("1. Calcular área")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                lado = float(input("Ingrese la longitud de un lado del hexágono: "))
                if lado <= 0:
                    print("⚠️ El lado debe ser un número positivo.")
                else:
                    area = calcular_area(lado)
                    print(f"El área del hexágono con lado {lado} es: {area:.2f} unidades cuadradas.")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar un número válido.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()