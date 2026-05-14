"""
Punto 1: el programa debe registrar varias personas para un evento
"""

while (True):
    nombre = input('Ingrese el nombre de la persona: ').upper()
    edad = int(input('Ingrese la edad de la persona: '))

    if (edad < 12):
        print('La persona no puede ingresar')
            
    elif (edad >= 12) and (edad < 17):
        print('La persona debe ingresar con acompañante')
            
    elif (edad >= 18):
        print('El usuario puede ingresar solo')
    
    match nombre:
        case 1:
            continue      

             
        case 2:
            if nombre == 'SALIR': 
                break
    
