def leerDatos():
    print("Convertidor de CM a KM, M y CM")
    distancia_cm = float(input("Escriba una distancia en cm: "))
    return distancia_cm

def calcular_conversion(distancia_cm):
    if distancia_cm <= 0:
        print("Escribe una distancia mayor que cero ")
        return None
    
    km = distancia_cm // 100000
    resto = distancia_cm % 100000
    
    m= resto // 100
    cm = resto % 100
    
    print(f"{int(distancia_cm)} CM son {int(km)} KM son {int(m)} M y {int(cm)} CM")
    
def ejercicio_3():
    distancia = leerDatos()
    calcular_conversion(distancia)
    