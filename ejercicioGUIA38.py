# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Determinar el mayor de dos números")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para determinar el mayor de dos números utilizando operadores aritméticos
def determinar_mayor(num1, num2):
    diferencia = num1 - num2
    if diferencia > 0:
        return f"{num1} es mayor que {num2}."
    elif diferencia < 0:
        return f"{num2} es mayor que {num1}."
    else:
        return f"Ambos números son iguales."

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar los dos números
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            
            # Determinar el mayor de los dos números
            resultado = determinar_mayor(num1, num2)
            
            # Mostrar el resultado
            print(resultado)
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
