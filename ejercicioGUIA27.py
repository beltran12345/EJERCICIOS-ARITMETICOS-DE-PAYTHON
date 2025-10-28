#              utilizando operadores aritméticos.
# -------------------------------------------------------------

def raiz_cuadrada():
    """Calcula la raíz cuadrada de un número usando operadores aritméticos."""
    print("\n--- CÁLCULO DE LA RAÍZ CUADRADA ---")
    
    # Se pide un número al usuario
    num = float(input("Ingrese un número: "))

    # Validar que el número no sea negativo
    if num < 0:
        print("❌ Error: No se puede calcular la raíz cuadrada de un número negativo.\n")
    else:
        # Se calcula la raíz cuadrada usando el exponente 0.5 (equivalente a raíz cuadrada)
        raiz = num ** 0.5
        print(f"La raíz cuadrada de {num} es: {raiz}\n")


# -------------------------------------------------------------
# Función principal del programa
# -------------------------------------------------------------
def main():
    """Función principal: controla el flujo del programa."""
    print("===========================================")
    print("     PROGRAMA: RAÍZ CUADRADA DE UN NÚMERO ")
    print("===========================================")

    raiz_cuadrada()  # Llamamos a la función que hace el cálculo

    print("Gracias por usar el programa. ¡Hasta pronto!")

# -------------------------------------------------------------
# Punto de entrada del programa
# -------------------------------------------------------------
if __name__ == "__main__":
    main()