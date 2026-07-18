citas = []

while True:

    print("======SISTEMA DE CITAS MEDICAS======")
    print("1. Registrar cita")
    print("2. Consultar agenda")
    print("3. Buscar paciente")
    print("4. Cancelar cita")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1": 

        nombre = input("Nombre del paciente: ")
        fecha = input("Fecha de la cita: ")
        hora = input("Ingrese hora de la cita:")

        ocupada = False

        for cita in citas:
            if cita["fecha"] == fecha and cita["hora"] == hora:
                ocupada = True

        if ocupada:
            print("Ese horario ya está ocupado")
        else:
            nueva_cita = {
                "nombre": nombre,
                "fecha": fecha,
                "hora": hora
            }

            citas.append(nueva_cita)
            print("cita registrada correctamente")

    elif opcion == "2":
        if  len(citas) == 0:
            print("No hay citas registradas")
        else:
            print("=====AGENDA MÉDICA=====")

            for cita in citas:
                print("-----------------")
                print("paciente: ", cita["nombre"])
                print("Fecha: ", cita["fecha"])
                print("Hora: ", cita["hora"])

    elif opcion == "3":

        paciente = input("Ingrese el nombre del paciente: ")

        encontrado = False

        for cita in citas: 
            if cita["nombre"].lower() == paciente.lower():
                print("Cita encontrada")
                print("paciente: ", cita["nombre"])
                print("Fecha: ", cita["fecha"])
                print("Hora: ", cita["hora"])
                encontrado = True

        if encontrado == False:
            print("El paciente no tiene citas registradas ")

    elif opcion == "4":

        paciente = input("Ingrese el nombre del paciente")

        encontrada = False

        for cita in citas:
            if cita["nombre"].lower() == paciente.lower():
                citas.remove(cita)
                encontrada = True
                print("Cita cancelada")
                break

        if encontrada == False:
            print("No se encontró la cita")

    
    elif opcion == "5":
        print("Programa finalizado")
        break

    else:
        print("Opcion no válida")