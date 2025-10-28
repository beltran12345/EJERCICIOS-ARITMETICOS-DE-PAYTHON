
# Programa: Cálculo del área de un triángulo
# Autor: [Tu nombre]
# Fecha: [Fecha actual]
# Descripción: Solicita la base y la altura de un triángulo
#              y calcula su área utilizando operadores aritméticos.
# -------------------------------------------------------------

def calcular_area_triangulo():
    """Calcula el área de un triángulo a partir de su base y altura."""
    print("\n--- CÁLCULO DEL ÁREA DE UN TRIÁNGULO ---")
    
    # Solicitar base y altura al usuario
    base = float(input("Ingrese la base del triángulo: "))
    altura = float(input("Ingrese la altura del triángulo: "))

    # Validar que los valores sean positivos
    if base <= 0 or altura <= 0:
        print("❌ Error: La base y la altura deben ser valores positivos.\n")
    else:
        # Fórmula del área: (base * altura) / 2
        area = (base * altura) / 2
        print(f"El área del triángulo es: {area}\n")


# -------------------------------------------------------------
# Función principal
# -------------------------------------------------------------
def main():
    """Función principal que controla el flujo del programa."""
    print("===========================================")
    print("     PROGRAMA: ÁREA DE UN TRIÁNGULO        ")
    print("===========================================")

    # Llamada a la función que hace el cálculo
    calcular_area_triangulo()

    print("Gracias por usar el programa. ¡Hasta pronto!")


# -------------------------------------------------------------
# Punto de entrada del programa
# -------------------------------------------------------------
if __name__ == "__main__":
    main