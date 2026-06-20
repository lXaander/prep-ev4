# Extender el menú creado en el ejercicio anterior, agregando las opciones de edición y
# eliminación, quedando así el programa:
# 1. Agregar integrante: igual que el ejercicio anterior.
# 2. Ver integrantes: igual que el ejercicio anterior.
# 3. Ver integrante: igual que el ejercicio anterior.
# 4. Actualizar integrante: se pide al usuario un RUT, se busca un integrante con ese
# RUT en la lista, y se piden solo los siguientes datos para actualizar: cargo y años de
# experiencia. Se recomienda dejar la búsqueda de integrantes por RUT como
# una función que retorne la posición del integrante o -1 si no existe, y esta la
# utilizando en esta opción, la opción anterior (3) y la siguiente (5).
# 5. Eliminar integrante: se pide al usuario un RUT, se busca un integrante con ese RUT
# en la lista y se elimina de esta.
# 6. Salir: Salir del menú principal y del programa.

MostrarMenu = True

empleados = []

def pos_empleado(rut):
    for i in range(len(empleados)):
        if empleados[i]['rut'] == rut:
            return i 
    return -1


def formato_empleado(empleado):
    i = 1
    print("Integrante ",i,": ")
    i +=1
    print("Rut: ", empleado['rut'])
    print("Nombre: ", empleado['nombre'])
    print("Cargo: ", empleado['cargo'])
    print("Años de experiencia: ", empleado['Años de experiencia'])
    print("seniority: ", empleado['seniority'])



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
def formato_integrantes():
    print("nada")

while MostrarMenu == True:
    print("Menu de trabajadores ")
    print("1) Agregar intengrantes ")
    print("2) Ver intengrantes ")
    print("3) Buscar intengrante por su rut")
    print("4) Actualizar datos de un intengrante")
    print("5) Eliminar intengrante")
    print("6) salir")
    opcion = input("Ingrese la opcion que desea ejecutar: ")

    if opcion == '1':
                    
            rut = input("Ingrese el rut de la persona con digito verificadador (12345678-1): ")
            if validar_rut(rut):
                nombre = input("Ingrese el nombre completo de la persona: ")
                print("cargos:  Desarrollador, QA, Diseñador o DevOp")
                cargo = input("Ingrese el cargo de la persona: ")

                cargo_norm = cargo.lower().strip()
                
                if cargo_norm == 'desarrollador' or cargo_norm == 'qa' or cargo_norm == 'diseñador' or cargo_norm == 'devop':
                    try:

                        exp = int(input("Ingrese los años de experiencia: "))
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

    elif opcion == '2':
        if len(empleados)> 0:  
            print("Lista de empleados registrados: ")
            for empleado in empleados:
                formato_empleado(empleado)
        else:
            print("No hay empleados registrados aun")

    elif opcion == '3':
        
        buscar = input("Ingrese el rut del empleado a buscar: ")
        encontrado = False
        
        for empleado in empleados:
            if empleado ['rut'] == buscar:
                encontrado = True
                formato_empleado(empleado)
        if encontrado == False:
            print("Empleado no fue encontrado.")


    elif opcion == '4':
        rut = input("Ingrese el rut del empleado a modificar: ")
        empleado_editar = pos_empleado(rut)
        if empleado_editar != -1:
            print("Datos actuales del trabajador: ")
            print(empleado)

            print("Datos a editar: ")
            empleados[empleado_editar]['cargo'] = input("Ingrese el nuevo cargo del empleado: ")

            try:
                empleados[empleado_editar]['Años de experiencia'] = int(input("Ingrese los nuevos años de experiencia"))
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
                empleados[empleado_editar]['seniority'] = seniority
                
            except ValueError:
                print("Los años de experiencia ingresados NO son validos, estos deben ser en numeros. ")
        else:
            print("Empleado no encontrado.")
        
    elif opcion == '5':
        rut = input("Ingrese el rut del empleado a ELIMINAR: ")
        eliminar = pos_empleado(rut)
        if eliminar != -1:
            empleados.pop(eliminar)
        else:
            print("Empleado no encontrado")

    elif opcion == '6':
        MostrarMenu = False
        print("Finalizando programa")

    else:
        print("La opcion ingresada no es valida")