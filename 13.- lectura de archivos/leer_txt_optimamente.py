# abrir archivo con with open
with open("13.- lectura de archivos\\texto.txt", encoding="UTF-8") as file:

    # leemos el contenido del archivo
    content = file.read()

    # mostramos el contenido
    print( content )

# no es necesario cerrarlo