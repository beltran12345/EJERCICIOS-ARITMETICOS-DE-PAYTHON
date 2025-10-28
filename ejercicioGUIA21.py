# Programa modular: Operaciones matemáticas básicas
# =====================================================

# --- Funciones de operaciones ---
def sumar(a, b):
    """Devuelve la suma de dos números."""
    return a + b

def restar(a, b):
    """Devuelve la resta de dos números."""
    return a - b

def multiplicar(a, b):
    """Devuelve el producto de dos números."""
    return a * b

def dividir(a, b):
    """Devuelve la división de dos números, validando división por cero."""
    if b == 0:
        return "❌ Error: No se puede dividir entre cero."
    return a / b

# --- Función principal ---
def calcular(operacion, num1, num2):
    """
    Función principal que recibe el tipo de operación y dos números.
    Devuelve el resultado correspondiente.
    """
    if operacion == 1:
        return sumar(num1, num2)
    elif operacion == 2:
        return restar(num1, num2)
    elif operacion == 3:
        return multiplicar(num1, num2)
    elif operacion == 4:
        return dividir(num1, num2)
    else:
        return "⚠️ Operación no válida."

# --- Menú principal ---
def menu():
    """
    Muestra un menú para seleccionar la operación y realizar cálculos repetidos.
    """
    while True:
        print("\n=== CALCULADORA MODULAR ===")
        print("1. Sumar dos números")
        print("2. Restar dos números")
        print("3. Multiplicar dos números")
        print("4. Dividir dos números")
        print("5. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 5:
                print("Gracias por usar la calculadora. ¡Hasta pronto!")
                break

            elif opcion in [1, 2, 3, 4]:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))

                resultado = calcular(opcion, num1, num2)
                print(f"✅ El resultado es: {resultado}")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar valores numéricos válidos.")

# --- Punto de entrada del programa ---
if __name__ == "__main__":
    menu()