# Función para mostrar el menú principal
def menu_principal():
    print("\n--- Menú Principal ---")
    print("1. Verificar si un número es múltiplo de otro")
    print("2. Salir")
    opcion = input("Elige una opción (1-2): ")
    return opcion

# Función para verificar si un número es múltiplo de otro
def es_multiplo(num1, num2):
    if num2 == 0:
        return "Error: No se puede dividir entre cero."
    elif num1 % num2 == 0:
        return f"{num1} es múltiplo de {num2}."
    else:
        return f"{num1} no es múltiplo de {num2}."

# Función principal que controla el flujo del programa
def main():
    while True:
        # Mostrar el menú principal
        opcion_principal = menu_principal()
        
        if opcion_principal == "1":
            # Solicitar los dos números
            num1 = int(input("Ingresa el primer número: "))
            num2 = int(input("Ingresa el segundo número: "))
            
            # Verificar si el primer número es múltiplo del segundo
            resultado = es_multiplo(num1, num2)
            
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
