#......funcion para calcular el volumen de un cilindro....


import math

def leer_datos():
    radio = float(input("Ingrese el radio de la base del cilindro: "))
    altura = float(input("Ingrese la altura del cilindro: "))
    return radio, altura

def calcular_volumen(radio, altura):
    return math.pi * (radio ** 2) * altura

def mostrar_resultado(volumen):
    print(f"El volumen del cilindro es: {volumen:.2f} unidades cúbicas\n")

def main():
    while True:
        print("=== CÁLCULO DEL VOLUMEN DE UN CILINDRO ===")
        radio, altura = leer_datos()
        volumen = calcular_volumen(radio, altura)
        mostrar_resultado(volumen)
        if input("¿Desea calcular otro? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
