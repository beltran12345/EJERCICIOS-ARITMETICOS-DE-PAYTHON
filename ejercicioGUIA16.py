
# Programa modular: Volumen de un cubo
# =============================================

# --- Función para calcular el volumen ---
def volumen_cubo(lado):
    """
    Calcula el volumen de un cubo dado el valor del lado.
    Fórmula: volumen = lado³
    """
    return lado ** 3

# --- Función principal ---
def calcular_volumen(lado):
    """
    Función principal que recibe el lado del cubo y devuelve su volumen.
    """
    return volumen_cubo(lado)

# --- Menú principal ---
def menu():
    """
    Muestra un menú para que el usuario pueda calcular el volumen
    de varios cubos hasta que decida salir.
    """
    while True:
        print("\n=== CÁLCULO DEL VOLUMEN DE UN CUBO ===")
        print("1. Calcular volumen")
        print("2. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 2:
                print("Gracias por usar el programa. ¡Hasta pronto!")
                break

            elif opcion == 1:
                lado = float(input("Ingrese la longitud del lado del cubo: "))
                if lado < 0:
                    print("⚠️ El lado no puede ser negativo.")
                else:
                    volumen = calcular_volumen(lado)
                    print(f"El volumen del cubo con lado {lado} es: {volumen:.2f} unidades cúbicas.")

            else:
                print("⚠️ Opción no válida. Intente de nuevo.")

        except ValueError:
            print("⚠️ Error: Debe ingresar un número válido.")

# --- Punto de entrada ---
if __name__ == "__main__":
    menu()
