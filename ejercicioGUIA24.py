# Programa modular: Cuadrado de un número
# ============================================

# --- Función para calcular el cuadrado ---
def cuadrado(numero):
    """
    Calcula el cuadrado de un número utilizando el operador de multiplicación.
    """
    return numero * numero

# --- Función principal ---
def calcular_cuadrado(numero):
    """
    Función principal que recibe un número como parámetro
    y devuelve su cuadrado.
    """
    return cuadrado(numero)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para calcular el cuadrado de un número
    o salir del programa.
    """
    while True:
        print("\n=== PROGRAMA: CUADRADO DE UN NÚMERO ===")
        print("1. Calcular cuadrado")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                numero = float(input("Ingrese un número: "))
                resultado = calcular_cuadrado(numero)
                print(f"El cuadrado de {numero} es: {resultado}")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar un número válido.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()