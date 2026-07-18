#Control de inventario de una tienda

inventario = []

while True:
    print("/-----------/MENÚ PRINCIPAL--------------")
    print("1.Agregar producto")
    print("2.Mostrar productos")
    print("3.Buscar producto")
    print("4.valor total")
    print("5.Salir")
    print("-----------------------------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        nombre = input("ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        cantidad = input("ingrese la cantidad del producto: ")

        producto = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }

        inventario.append(producto)
    elif opcion == "2":
        for p in inventario:
            print(p)

    elif opcion == "3":
        buscar = input("nombre del producto a buscar: ")
        for p in inventario:
            if p["nombre"] == buscar:
                print(p)

    elif opcion == "4":
        total = 0
        for p in inventario:
            total += p[precio] * p[cantidad]
            print("El total es: ", total)

    elif opcion == "5":
        break

    