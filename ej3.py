# Ejercicio 3
# Crea un programa que permita agregar productos a un carrito de compras hasta que el
# usuario escriba “pagar”..
# Por cada producto, solicita:
# ● Nombre.
# ● Precio unitario.
# ● Cantidad.
# Existen descuentos acumulativos de acuerdo al valor total de la compra, los cuales son los
# siguientes:
# ● Mayor a $300.000: 15%
# ● Mayor a $200.000: 12%
# ● Mayor a $100.000: 10%
# ● Mayor a $50.000: 8%
# Crea una función que reciba el subtotal y retorne el descuento correspondiente.
# Guarda cada producto en una lista de diccionarios.
# Al finalizar, muestra:
# ● El detalle de cada producto.
# ● El total de descuentos aplicados.
# ● El monto final a pagar.
# ● El producto con mayor gasto total.


mostrarmenu = True

def descuento():
    print("tramos de descuento")

while mostrarmenu == True:
    producto = input("Ingrese el nombre del producto( con pagar se iniciara el pago): ")

    if producto == 'pagar':
        mostrarmenu = False
        continue
    
    precio = int(input("Ingrese el valor unitario del producto: "))
    cantidad = int(input("Ingrese la cantidad de producto solicitado: "))
