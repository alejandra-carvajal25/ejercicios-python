#Cajero automático

saldo = 1000000

while True:

    print("-----------------------")
    print("----/MENÚ PRINCIPAL----")
    print("1. consultar Saldo")
    print("2. efectuar depósito")
    print("3. realizar Retiro")
    print("4. salir")
    print("-----------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("Su saldo es: ", saldo)
    elif opcion == "2":
        monto = float(input("Ingrese el monto a depositar: "))
        saldo += monto
    elif opcion == "3":
        monto = float(input("Ingrese el monto a retirar: "))
        if monto <= saldo:
            saldo -= monto 

        else:
            print("Fondos insuficientes")


    elif opcion == "4":
        print("----------------------------------")
        print("GRACIAS POR USAR NUESTRO CAJERO")
        print("----------------------------------")
        break
    else:
        print("opcion invalida, intente de nuevo")

    