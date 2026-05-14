"""
Punto dos: el programa es un sistema de descuentos debecalcular el total a pagar por el tipo de cliente

"""
valorCompra = 0
totalPagar = 0

nombreCliente = input('Ingrese el nombre del cliente: ')
tipoCliente = input('Ingrese el tipo de cliente "normal" "premium" o "vip":  ').lower()
valorCompra = int(input('Imgrese el valor de la compra: '))
if tipoCliente == 'normal':
    totalPagar = valorCompra

elif  tipoCliente == 'premium':
   totalPagar = (valorCompra - (valorCompra * 10)/ 100)

elif tipoCliente == 'vip':
   totalPagar =  (valorCompra - (valorCompra * 20)/ 100)

elif valorCompra >= 500000:
   totalPagar = (valorCompra - (valorCompra * 5)/ 100)

print(f'Su valor a pagar es de {totalPagar}')