"""
punto tres: promedio de notas en un estudiante el programa debe permitir ingresar 3 noas de un estudiante y sacar un promedio de esas notas y calificarlas
"""

notaUno = 0
notaDos = 0
notaTres = 0
promedioNotas = 0

estudiantesIng = int(input('Cuantos estudiantes va a ingresar: '))
nombre = input('Ingrese el nombre del estudiante: ')
notaUno = float(input('Ingrese la nota del estudiante: '))
notaDos = float(input('Ingrese la nota del estudiante: '))
notaTres = float(input('Ingrese la nota del estudiante: '))
    
promedioNotas = (notaUno + notaDos + notaTres) / 3
if (promedioNotas > 3.0):
    print(f' el estudiante {nombre} esta repobrado  ')

elif (promedioNotas >= 3.0) and (promedioNotas <= 3.7):
    print(f'la nota del estudiante {nombre} es aceptable  ')

elif (promedioNotas >= 3.8) and (promedioNotas <= 4.4):
    print(f'la nota del estudiante {nombre} es bueno ')

elif (promedioNotas >= 4.5) and (promedioNotas <= 5.0):
    print(f'La nota del estudiante {nombre} es excelente')

else:
    print('agregue notas de 1.0 a 5.0')