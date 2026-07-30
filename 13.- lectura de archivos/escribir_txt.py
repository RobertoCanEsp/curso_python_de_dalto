with open( "13.- lectura de archivos\\texto.txt", "w", encoding="UTF-8") as file:
    # sobre escribir el archivo
    # file.write("simon XD")

    # agregar nuevas lineas
    file.writelines("Hola Master\n")
    file.writelines(["Hola linea 2\n", "Master linea 3\n"])