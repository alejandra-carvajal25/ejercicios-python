#Sistema de reservas para Hotel

habitaciones = []

while True:
    print("=============HOTEL============")
    print("1. Registrar reserva")
    print("2. Consultar habitaciones")
    print("3. Cancelar reservas")
    print("4. Mostrar reservas")
    print("5. salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":

        nombre = input("Nombre del huesped: ")
        habitacion = int(input("Número de habitación: "))
        dias = int(input("Ingrese el numero de días que desean hospedarse: "))

        existe = False

        for reserva in habitaciones:
            if reserva["Habitación"] == habitacion:
                existe = True

            if existe:
                print("La habitación ya está ocupada")
            else:
                total = dias * 120000

                datos = {
                    "Habitación": habitacion,
                    "Nombre": nombre,
                    "Días": dias,
                    "total": total,
                }

                habitaciones.append(datos)

                print("Reserva registrada correctamente!")
                print("----------------------------")
                print("Total a pagar: $", total)

            
    elif opcion == "2":
        if len (habitaciones) == 0:
            print("No hay habitaciiones ocupadas")
        else:
            print("Habitaciones ocupadas")
            for reserva in habitaciones:
                print("Habitaciom: ", reserva["habitacion"],"Huesped: ", reserva["Nombre"])

    
    elif opcion == "3":

        numero = int(input("Ingrese número de habitación: "))

        encontrada = False

        for reserva in habitaciones:
            if reserva["Habitacion"] == numero:
                habitaciones.remove(reserva)
                encontrada = True
                print("Reserva camncelada")

        if encontrada == False:
            print("No existe una reserva para esta habitacion")

    
    elif opcion == "4":
        if len(habitaciones) == 0:
            print("No hay reservas registradas")
        else:
            print("======RESESRVAS======")

            for reserva in habitaciones:
                print("------------------------")
                print("Habitacion: ", reserva["habitacion"])
                print("Huesped: ", reserva["nombre"])
                print("Días: ", reserva["dias"])
                print("Total: ", reserva["total"])

    elif opcion == "5":
        print("programa finalizado")
        break

    else:
        print("opcion no valida")




