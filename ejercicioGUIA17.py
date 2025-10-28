#...funci para pasar de kilogramos a libras.... .....on

def leer_datos():
    libras = float(input("Ingrese el peso en libras: "))
    return libras

def convertir_a_kilogramos(libras):
    return libras * 0.453592

def mostrar_resultado(kilogramos):
    print(f"El peso equivale a {kilogramos:.2f} kilogramos.\n")

def main():
    while True:
        print("=== CONVERSIÓN DE LIBRAS A KILOGRAMOS ===")
        libras = leer_datos()
        kilogramos = convertir_a_kilogramos(libras)
        mostrar_resultado(kilogramos)
        if input("¿Desea convertir otro valor? (s/n): ").lower() != 's':
            break
    print("Programa finalizado.")

main()
