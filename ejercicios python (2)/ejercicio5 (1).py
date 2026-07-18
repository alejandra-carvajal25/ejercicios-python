#Agenda de contactos

contactos = []

while True:
    
    print("=================MENú=====================")
    print("1. Registrar nuevo contacto: ")
    print("2. Buscar información")
    print("3. Mostrar lista de contactos")
    print("4. Eliminar registros")
    print("5. salir")
    print("-------------------------------------------")

    opcion = int(input("Ingrese el número de la opción: "))

    if opcion == 1:

        nombre = input("Ingrese el nombre aquí: ")
        telefono = int(input("Ingrese el numero de telefono aquí: "))
        contactos.append([nombre, telefono])

    elif opcion == 2:
        buscar = input("Ingrese el nombre a buscar")

        for c in contactos:
            if c[0] == buscar:
                print("Información encontrada: ", c)

    elif opcion == 3:

        for c in contactos:
            print(c)

    elif opcion == 4:

        eliminar = input("Cual nombre desea eliminr? ")

        for c in contactos:
            if c[0] == eliminar:
                contactos.remove(c)
                print("--------------------------")
                print("Contacto eliminado")
                print("--------------------------")

    elif opcion == 5:
        break
    

