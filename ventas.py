# Programa para registrar ventas diarias 

ventas = float(input("Ingrese el monto de la venta realizada (o Ingrese cero para finalizar):"))
ventas_acumuladas = 0

while ventas != 0:
    ventas_acumuladas += ventas
    print((f"Ventas acumuladas hasta ahora son: {ventas_acumuladas}"))
    ventas = float(input("Ingrese el monto de la venta realizada (O ingrese cero para finalizar el dia): "))

if ventas == 0: 
    print(f"El total de ventas del dia es: {ventas_acumuladas}")
    print ("Fin del programa de registro de ventas diarias. Descanse seguimos mañana.")








        









     

