#Analizador de texto

while True:
    texto = input("Ingrese el texto: ")

    if texto.lower == "salir":
        break

    palabras = len(texto.split())

    caracteres = len(texto)

    vocales = 0
    for letra in texto.lower():
        if letra in "aeiou":
            vocales += 1



    print("cantidad de palabras", palabras)
    print("cantidad de caracteres", caracteres)
    print("cantidad de vocales", vocales)

#Esta es la ooperacion basica que le adicioné

    print("Texto en mayúsculas: ", texto.upper())
    print("Texto en minúsculas: ", texto.lower())