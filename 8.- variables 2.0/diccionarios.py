# creando diccionario con dict()
diccionario = dict(nombre = "roberto", apellido = "canizalez")
print(diccionario)

diccionario = {
    "nombre": "roberto",
    "apellido": "canizalez",
}

# creando diccionarios con fromkeys (funciona usando algo iterable)
diccionario = dict.fromkeys(["nombre","apellidos"])
print(diccionario)


# creando diccionarios con fromkeys y añadir un valor por defecto
diccionario = dict.fromkeys(["nombre","apellidos"], "nose")
print(diccionario)
