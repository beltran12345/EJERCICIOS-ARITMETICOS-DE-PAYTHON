# Programa modular: División de dos números
# ============================================

# --- Función para dividir ---
def dividir(a, b):
    """
    Recibe dos números y devuelve la división a / b.
    Valida que b no sea cero.
    """
    if b == 0:
        return "❌ Error: No se puede dividir entre cero."
    return a / b

# --- Función principal ---
def calcular_division(num1, num2):
    """
    Función principal que recibe dos números como parámetros
    y devuelve el resultado de la división.
    """
    return dividir(num1, num2)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para calcular la división de dos números
    o salir del programa.
    """
    while True:
        print("\n=== PROGRAMA: DIVISIÓN DE DOS NÚMEROS ===")
        print("1. Calcular división")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                resultado = calcular_division(num1, num2)
                print(f"El resultado de {num1} ÷ {num2} es: {resultado}")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar valores numéricos válidos.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()