#......funcion para calcular volumen de una esfera....
def esfera(self,volumen,radio):
   self.volumen= volumen
   self.radio = radio
   
def determinaresfera(self):
   return (self.volumen* self.radio) / 2

def main():
   while True:
      print(" menu de la esfera ")
      print("1) determinar el volumen del la esfera")
      print("2) salir ")
      opcion = input("escoje una opcion: ")

      if opcion == "1":
         base = float(input("calcular el volumen de una esfera: "))
         altura = float(input("ingresa elradio de la esfera"))
         figura = esfera(base, altura)
         print(f"el volumen dela esfera es:{figura.calcular_esfera()}")
      elif opcion == "2":
         print("fin de ejecucion")
      else:
         print("no existe esa opcion ")
         

if __name__ == "__main__":
   main()