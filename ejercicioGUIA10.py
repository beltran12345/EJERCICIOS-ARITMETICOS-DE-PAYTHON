#...funcion para deteerminar el volumen de un prisma rectangular con longuitud.....
def leer_datos():
    longitud = float(input("Ingrese la longitud del prisma: "))
    ancho = float(input("Ingrese el ancho del prisma: "))
    altura = float(input("Ingrese la altura del prisma: "))
    return longitud, ancho, altura

def calcular_volumen(longitud, ancho, altura):
    volumen = longitud * ancho * altura
    return volumen

def mostrar_resultado(volumen):
    print(f"El volumen del prisma rectangular es: {volumen:.2f} unidades cúbicas.\n")

def main():
    while True:
        print("=== CÁLCULO DEL VOLUMEN DE UN PRISMA RECTANGULAR ===")
        longitud, ancho, altura = leer_datos()
        volumen = calcular_volumen(longitud, ancho, altura)
        mostrar_resultado(volumen)
        
        opcion = input("¿Desea calcular otro volumen? (s/n): ").lower()
        if opcion != 's':
            break
    print("Programa finalizado.")

main()