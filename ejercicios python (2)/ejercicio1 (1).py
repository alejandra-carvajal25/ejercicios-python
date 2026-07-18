#REGISTRO ACADEMICO DE ESTUDIANTES

print("--------------------------------------------")
print("\n ---Registro académico  de estudiantes---")
print("--------------------------------------------")

estudiantes = []

nombre = []

nombre = input("Ingrese el nombre del estudiante: ")
edad = int(input("ingrese la edad del estudiante: "))
grado = input("Ingrese el grado en el que se encuentra el estudiante: ")

registro = [nombre, edad, grado]



notas = []

for i in range (3):
    while True:
        nota = int(input(f"ingrese una nota {i + 1}: "))
        try:
            nota = float(nota)
            notas.append(nota)
            break
        except:
            print("ingrese numero valido")

    promedio = sum(notas) / len(notas)

    estado = []
    if promedio <= 30:
        print("Aprueba")
    else:
        print("Reprueba")


    registro = {
        "nombre": nombre,
        "promedio": promedio,
        "estado": estado

    }

    estudiantes.append(estudiantes)


    