
#...funcion para calculargrados celsius a fahrenheit.....

def leer_datos():
    celsius = float(input("Ingrese la temperatura en grados Celsius: "))
    return celsius

def convertir_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def mostrar_resultado(fahrenheit):
    print(f"La temperatura en Fahrenheit es: {fahrenheit:.2f} °F\n")

def main():
    while True:
        print("=== CONVERSIÓN DE CELSIUS A FAHRENHEIT ===")
        celsius = leer_datos()
        fahrenheit = convertir_a_fahrenheit(celsius)
        mostrar_resultado(fahrenheit)
        if input("¿Desea convertir otra temperatura? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()