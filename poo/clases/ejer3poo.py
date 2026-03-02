import math
class Ejercicio3():
    def __init__(self):
        self.distancia_cm = 0
        self.km = 0
        self.resto = 0 
        self.m = 0
        self.cm = 0
        
    def leerDatos(self):
        print("Convertidor de CM a KM, M y CM")
        self.distancia_cm = float(input("Escriba una distancia en cm: "))
        return self.distancia_cm

    def calcular_conversion(self):
        if self.distancia_cm <= 0:
            print("Escribe una distancia mayor que cero ")
            return None
            
        self.km = self.distancia_cm // 100000
        self.resto = self.distancia_cm % 100000
            
        self.m= self.resto // 100
        self.cm = self.resto % 100
            
        print(f"{int(self.distancia_cm)} CM son {int(self.km)} KM son {int(self.m)} M y {int(self.cm)} CM")
            
  