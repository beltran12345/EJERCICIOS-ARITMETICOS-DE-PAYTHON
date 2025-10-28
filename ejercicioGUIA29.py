# Programa: Determinar si un número es par o impar
# Autor: [Tu nombre]
# Fecha: [Fecha actual]
# Descripción: Solicita un número al usuario y determina
#              si es par o impar utilizando el operador módulo (%).
# -------------------------------------------------------------

def par_impar():
    """Determina si un número es par o impar usando el operador módulo (%)"""
    print("\n--- VERIFICAR SI UN NÚMERO ES PAR O IMPAR ---")
    
    # Pedir al usuario un número entero
    num = int(input("Ingrese un número entero: "))

    # Usamos el operador módulo (%) para verificar si es divisible entre 2
    if num % 2 == 0:
        print(f"El número {num} es PAR.\n")
    else:
        print(f"El número {num} es IMPAR.\n")


# -------------------------------------------------------------
# Función principal
# -------------------------------------------------------------
def main():
    """Función principal que controla el flujo del programa."""
    print("===========================================")
    print("     PROGRAMA: PAR O IMPAR                 ")
    print("===========================================")

    # Llamada a la función que determina paridad
    par_impar()

    print("Gracias por usar el programa. ¡Hasta pronto!")


# -------------------------------------------------------------
# Punto de entrada del programa
# -------------------------------------------------------------
if __name__ == "__main__":
    main()
