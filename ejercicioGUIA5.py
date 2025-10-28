#...funcion para calcular el area de un circulo....#....
import math

def leer_datos():
    radio = float(input("Ingrese el radio del círculo: "))
    return radio

def calcular_area(radio):
    return math.pi * (radio ** 2)

def mostrar_resultado(area):
    print(f"El área del círculo es: {area:.2f} unidades cuadradas\n")

def main():
    while True:
        print("=== CÁLCULO DEL ÁREA DE UN CÍRCULO ===")
        radio = leer_datos()
        area = calcular_area(radio)
        mostrar_resultado(area)
        if input("¿Desea calcular otro? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()