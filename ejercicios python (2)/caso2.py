
#sistema de ventas para una tienda

ventas = []
productos = []

while True:
    
    print("================MENÚ===============")
    print("1. Registrar producto")
    print("2. realizar venta")
    print("3. ver total")
    print("4. salir")
    print("-----------------------------------")

    opcion = int(input("Elija una opcion: "))

    if opcion == 1:

        nombre = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        cantidad = int(input("Ingrese la cantidad de productos: "))
        productos.append([nombre, precio, cantidad])

    elif opcion == 2:
        
        nombre = input("Ingrese el producto a vender")
        for p in productos:
            if p[0] == nombre and p[2] > 0:
                p[2] -= 1
                ventas.append(p[2])
                print("venta realizada")

    elif opcion == 3:

        total = sum(ventas)
        print("El total de las ventas del día de hoy es: ", total)

    elif opcion == 4:
        break

