# cree un programa en Python que permita a un usuario calcular la comisión que obtendrá un
# vendedor en base a las ventas realizadas durante el día. Para esto, se le pedirá al usuario
# la cantidad de ventas realizadas, y por cada una de ellas, se preguntará por el precio y el
# tipo del producto para calcular la comisión obtenida y el total vendido.
# Para el cálculo de la comisión, cree y use una función que reciba el precio de un producto y
# el tipo de este como argumentos, y en base a esto, calcule la comisión que se le da al
# vendedor de este producto en base a los siguientes tipos:
# ● Alimentos: 5% de comisión
# ● Aseo: 8% de comisión
# ● Ropa: 10% de comisión
# ● Tecnología: 17% de comisión.
# ● Cualquier otro: 0% de comisión
# Por ejemplo: si el precio del producto es 10000 y su tipo es “Aseo”, se calcula el 8% de
# 10000 = 10000 * 0.08 = 800.
# Una vez calculadas todas las comisiones, se debe mostrar al usuario la suma de estas y el
# total vendido.

def comision(precio,tipo):
    tipolow = tipo.lower().strip()
        
    if tipolow == 'alimentos':
        comi = precio*0.05
        print("Su Articulo es ALIMENTOS por lo cual la comision sera del 5%")

    elif tipolow == 'aseo':
        comi = precio*0.08
        print("Su Articulo es ASEO por lo cual la comision sera del 8%")

    elif tipolow == 'ropa':
        comi = precio*0.1
        print("Su Articulo es ROPA por lo cual la comision sera del 10%")

    elif tipolow == 'tecnologia':
        comi = precio*0.17
        print("Su Articulo es aseo por lo cual la comision sera del 17%") 

    else:
        print("Su articulo no otorga comision al no encajar en las categorias con comisiones")
    return comi
    
try:
    i = 0
    cantventas = int(input("ingrese la cantidad de ventas realizadas: "))
    if cantventas > 0:
        totalv = 0
        comA = 0
        for i in range(cantventas):
            precio = int(input("Ingrese el precio del producto: "))
            tipo = input("Ingrese el tipo del producto: ")

            com = comision(precio,tipo)
            totalv = totalv + precio
            comA = comA + com

            i += 1

    else:
        print("La cantidad de ventas no puede ser menor o igual a 0")



except ValueError:
    print("La cantidad de ventas ingresada no es valida: ")


print("Total vendido: ", totalv)
print("Total de comision obtenida: ",comA)


