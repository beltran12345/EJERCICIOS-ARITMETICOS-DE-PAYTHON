
# Programa modular: Producto de dos números
# ==============================================

# --- Función para multiplicar ---
def multiplicar(a, b):
    """
    Recibe dos números y devuelve su producto.
    """
    return a * b

# --- Función principal ---
def calcular_producto(num1, num2):
    """
    Función principal que recibe dos números como parámetros
    y devuelve el resultado de su multiplicación.
    """
    return multiplicar(num1, num2)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para que el usuario pueda calcular el producto
    de dos números o salir del programa.
    """
    while True:
        print("\n=== PROGRAMA: PRODUCTO DE DOS NÚMEROS ===")
        print("1. Calcular producto")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                resultado = calcular_producto(num1, num2)
                print(f"El producto de {num1} y {num2} es: {resultado}")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar valores numéricos válidos.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()