# Ejercicio 2
# Crea un programa que permita registrar la cantidad de minutos dedicados a distintas
# actividades físicas durante una semana.
# El usuario ingresará actividades hasta escribir “fin”.
# Por cada actividad, solicita:
# ● Nombre de la actividad.
# ● Minutos realizados.
# Las actividades deben almacenarse en un diccionario donde la clave sea el nombre de la
# actividad y el valor corresponda al total acumulado de minutos.
# Crea una función que reciba la cantidad de minutos y retorne las calorías estimadas
# quemadas, considerando que se queman 6 calorías por minuto.
# Al finalizar, muestra:
# ● Los minutos totales entrenados.
# ● Las calorías estimadas.
# ● La actividad con más tiempo acumulado.


actividades = {

}

def calorias(tiempo):

    calq = 6* tiempo
    return calq



mostrarmenu = True

while mostrarmenu == True:

    actividad = input("Ingrese el nombre de la actividad (fin para finalizar): ")
    actn = actividad.lower().strip()

    if actn == 'fin':
        mostrarmenu = False
        continue 
    try:
        tiempo = int(input("Ingrese la cantidad de minutos que realizo la acción: "))
        if tiempo > 0:
            if actividad in actividades:
                actividades[actividad] += tiempo

            else:
                actividades[actividad] = tiempo

        else:

            print("El tiempo ingresado no puede ser menor o igual a 0")


    except ValueError:
        print("El valor ingresado no es numerico")

totalm = sum(actividades.values())
totalc = calorias(totalm)
if len(actividades) > 0:
    mayor = max(actividades , key=actividades.get)
    print("Total de minutos entrenados: ",totalm)
    print("Calorias estimadas quemadas: ",totalc)
    print("Actividad con mas tiempo dedicada: ",mayor)
else:
    print("No se registraron actividades ")