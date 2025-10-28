#...funcion para calcular el volumen de un cono con radio base y altura...#....

import math

def leer_datos():
    radio = float(input("Ingrese el radio de la base del cono: "))
    altura = float(input("Ingrese la altura del cono: "))
    return radio, altura

def calcular_volumen(radio, altura):
    return (1/3) * math.pi * (radio ** 2) * altura

def mostrar_resultado(volumen):
    print(f"El volumen del cono es: {volumen:.2f} unidades cúbicas\n")

def main():
    while True:
        print("=== CÁLCULO DEL VOLUMEN DE UN CONO ===")
        radio, altura = leer_datos()
        volumen = calcular_volumen(radio, altura)
        mostrar_resultado(volumen)
        if input("¿Desea calcular otro? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
