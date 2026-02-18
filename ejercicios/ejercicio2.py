def leerDatos():
    print('ECUACIÓN A X + B = 0')
    a = float(input('Escriba el valor del coeficiente a: '))
    b = float(input('Escriba el valor del coeficiente b: '))
    return a,b

def calcularResultado(a,b):
    if a == 0 and b == 0:
        print('Todos los números son solución')
        return None
    else:
        if a == 0:
            print('La ecuación no tiene solución')
            return None
        else:
            x = -b / a
            print(f'La ecuación tiene una solución: {x}')
            
def ejercicio_2():
    a,b = leerDatos()
    calcularResultado(a,b)
    
