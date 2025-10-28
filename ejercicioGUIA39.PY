# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Calcular el promedio de dos números")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para calcular el promedio de dos números
def calcular_promedio(num1, num2):
    promedio = (num1 + num2) / 2
    return promedio

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar los dos números
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            
            # Calcular el promedio de los dos números
            promedio = calcular_promedio(num1, num2)
            
            # Mostrar el resultado
            print(f"El promedio de {num1} y {num2} es: {promedio:.2f}")
        
        elif opcion_principal == "2":
            # Salir del programa
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    main()
