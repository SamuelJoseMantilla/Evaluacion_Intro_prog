"""
Punto 4: el prorgama require registrar 5 sismos ocurridos durante un dia en 5 ciudades de colombia
"""
sumaSimos = 0
sismo = 0
ciudad = 0
promedioSismo = 0
def leer_promedio(ciudad):
    for i in range (5):    
        sismo = float(input('Ingrese la magnitud del sismo: '))   
        sumaSimos += sismo
    promedioSismo = sumaSimos / 5

    return promedioSismo




ciudadUno = input('Ingrese  la primera ciudad: ')
ciudadDos = input('Ingrese la segundo ciudad: ')
ciudadTres = input('Ingrese la tercera ciudad: ')
ciudadCuatro = input('Ingrese la cuarta ciudad: ')
ciudadCinco = input('Ingrese la quinta ciudad: ')

ciudad += ciudadCinco , ciudadCuatro , ciudadTres , ciudadDos , ciudadUno
                  
if leer_promedio(ciudad):
    print   
