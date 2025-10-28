# -------------------------------------------------------------
# Programa: Cálculo del radio y circunferencia de un círculo
# Autor: [Tu nombre]
# Fecha: [Fecha actual]
# Descripción: Solicita el radio de un círculo y calcula su
#              circunferencia utilizando operadores aritméticos.
# -------------------------------------------------------------

def circunferencia_circulo():
    """Calcula la circunferencia de un círculo a partir de su radio."""
    print("\n--- CÁLCULO DE LA CIRCUNFERENCIA DE UN CÍRCULO ---")
    
    # Pedir al usuario el radio
    radio = float(input("Ingrese el radio del círculo: "))

    # Validar que el radio sea positivo
    if radio <= 0:
        print("❌ Error: El radio debe ser un valor positivo.\n")
    else:
        # Fórmula de la circunferencia: 2 * pi * radio
        pi = 3.1416
        circunferencia = 2 * pi * radio
        print(f"La circunferencia de un círculo con radio {radio} es: {circunferencia}\n")


# -------------------------------------------------------------
# Función principal
# -------------------------------------------------------------
def main():
    """Función principal que controla el flujo del programa."""
    print("===========================================")
    print("     PROGRAMA: CIRCUNFERENCIA DE UN CÍRCULO")
    print("===========================================")

    # Llamada a la función que calcula la circunferencia
    circunferencia_circulo()

    print("Gracias por usar el programa. ¡Hasta pronto!")


# -------------------------------------------------------------
# Punto de entrada del programa
# -------------------------------------------------------------
if __name__ == "__main__":
    main()