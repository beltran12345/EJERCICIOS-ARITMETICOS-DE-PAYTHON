# Programa modular: Resta de dos números
# ============================================

# --- Función para restar ---
def restar(a, b):
    """
    Recibe dos números y devuelve la resta (a - b).
    """
    return a - b

# --- Función principal ---
def calcular_resta(num1, num2):
    """
    Función principal que recibe dos números como parámetros
    y devuelve el resultado de su resta.
    """
    return restar(num1, num2)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para que el usuario pueda realizar la resta
    o salir del programa.
    """
    while True:
        print("\n=== PROGRAMA: RESTA DE DOS NÚMEROS ===")
        print("1. Calcular resta")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                resultado = calcular_resta(num1, num2)
                print(f"La resta de {num1} menos {num2} es: {resultado}")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar valores numéricos válidos.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()