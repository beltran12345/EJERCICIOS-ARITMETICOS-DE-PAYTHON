
#...funcion para determinar el volumen de una poiramide .....

def leer_datos():
    largo = float(input("Ingrese el largo de la base: "))
    ancho = float(input("Ingrese el ancho de la base: "))
    altura = float(input("Ingrese la altura de la pirámide: "))
    return largo, ancho, altura

def calcular_volumen(largo, ancho, altura):
    return (1/3) * largo * ancho * altura

def mostrar_resultado(volumen):
    print(f"El volumen de la pirámide es: {volumen:.2f} unidades cúbicas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL VOLUMEN DE UNA PIRÁMIDE ===")
        largo, ancho, altura = leer_datos()
        volumen = calcular_volumen(largo, ancho, altura)
        mostrar_resultado(volumen)
        if input("¿Desea calcular otro volumen? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
