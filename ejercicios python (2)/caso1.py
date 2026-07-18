
#Sisrtema de gestión biblioteca

libros = []
prestamos = []

while True:

    print("1. Registrar libro")
    print("2. ver libro")
    print("3. Prestar libro")
    print("4. devolver libro")
    print("5. Salir")

    opcion = int(input("Ingrese la opcion: "))

    if opcion == 1:
        nombre = input("Ingrese el nombre del libro: ")
        libros.append([nombre, "Disponibles"])

    elif opcion == 2:
        for l in libros:
            print(l)

    elif opcion == 3:
        nombre = input("nombre del libro a prestar: ")
        for l in libros:
            if l[0] == nombre and l[1] == "Disponibles":
                l[1] = "prestado"
                prestamos.append(nombre)
                print("Libro prestado")

    elif opcion == 4:
        nombre = input("ingrese el nombre del libro a devolver: ")

        for l in libros:
            if l[0] == nombre and l[1] == "prestado":
                l[1] = "Disponible"
            prestamos.remove(nombre)
            print("Libro devuelto con exito")

    elif opcion == 5:
        break

