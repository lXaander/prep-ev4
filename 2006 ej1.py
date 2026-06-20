# Crear un programa en Python que permita registrar y clasificar a los integrantes de un
# equipo informático. Primero, el programa debe preguntar la cantidad de integrantes del
# equipo, el cual debe ser un número entero mayor a 4. Luego, por cada integrante, se debe
# preguntar:
# ● RUT: debe venir con guión y dígito verificador. Lo que está antes del guión debe ser
# de largo 7 u 8 y ser numérico, y lo que está después (dígito verificador) debe ser un
# dígito o k.
# ● Nombre completo: String con cualquier largo, cargo (que solo puede ser
# “Desarrollador”, “QA”, “Diseñador” o “DevOps”), y años de experiencia. Estos datos
# se deben guardar como un diccionario, al cual también se le debe agregar el campo
# “seniority” en base a los años de experiencia:
# ● Entre 0 y 3: junior.
# ● entre 3 y 6: semi-senior.
# ● Entre 6 y 10: senior.
# ● Más de 10: specialist.
# Este diccionario debe ser agregado a una lista, que debe ir almacenando los datos de todos
# los integrantes.
# Finalmente, el programa debe mostrar la lista de los integrantes al usuario.
# Por ejemplo, si se ingresa un integrante con los siguientes datos:
# ● RUT: 11111111-1
# ● Nombre: Luis Alberto Canales Sierra
# ● Cargo: QA
# ● Años de experiencia: 7
# Se debe guardar el siguiente diccionario en la lista:
# {
# “rut”: “11111111-1”,
# “nombre”: “Luis Alberto Canales Sierra”,
# “cargo”: “QA”,
# “anios_experiencia”: 7,
# “seniority”: “senior”
# }

empleados = []

def validar_rut(rut):

    rut_separado = rut.split("-")
    if len(rut_separado[1]) > 1:
        print("el digito verificador no puede ser mayor a 1 caracter")
        return False
    if len(rut_separado[0]) not in [7,8]:
        print("El largo del rut antes del digito verificador debe ser 7 u 8")
        return False
    if (len(rut_separado[0]) in [7, 8] and
        rut_separado[0].isdigit() and len(rut_separado[1]) == 1 and (rut_separado[1].isdigit() or rut_separado[1].lower() == 'k')):
        return True

try:
    cant_integrantes = int(input("Ingrese la cantidad de integrantes del equipo: "))
    if cant_integrantes >= 4:

        for i in range(cant_integrantes):
            
            rut = input("Ingrese el rut de la persona con digito verificadador (12345678-1): ")
            if validar_rut(rut):
                nombre = input("Ingrese el nombre completo de la persona: ")
                print(" Desarrollador, QA, Diseñador o DevOp")
                cargo = input("Ingrese el cargo de la persona: ")

                cargo_norm = cargo.lower().strip()
                
                if cargo_norm == 'desarrollador' or cargo_norm == 'qa' or cargo_norm == 'diseñador' or cargo_norm == 'devop':
                    try:

                        exp = int(input("Ingrese los años de experiencia: "))
                        if exp < 0:
                            print("Los años de experiencia no pueden ser negativos")
                        if exp <= 3:
                            print("Asignado como junior")
                            seniority = 'junior'
                        elif exp <= 6:
                            print("Asignado como semi-senior")
                            seniority = 'semi-senior'
                        elif exp <= 10:
                            print("Asignado como senior")
                            seniority = 'senior'
                        elif exp > 10:
                            print("Asignado como specialist")
                            seniority = 'specialist'
                        else:
                            print("la cantidad de años de experiencia no puede ser menor a 0")


                            empleado = {
                                "rut": rut,
                                "nombre": nombre,
                                "cargo" : cargo,
                                "Años de experiencia" : exp,
                                "seniority" : seniority
                            }
                            empleados.append(empleado)

                    except ValueError:
                        print("La cantidad de años de experiencia debe ser ingresado en numeros")

                else:
                    print("El cargo ingresado no es valido")


        else:    
            print("El rut debe tener minimo 6 caracteres para ser valido. ")
    else:
        print("La cantidad de integrnates no puede ser menor a 4 ")
except ValueError:
    print("No se ingreso un caracter numerico")