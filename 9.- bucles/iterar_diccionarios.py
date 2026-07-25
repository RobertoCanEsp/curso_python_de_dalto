diccionario = {
    "nombre" : "roberto",
    "apellido" : "canizalez",
    "subs" : 0,
}

print(diccionario)




#  recorriendo diccionario para obtener las claves
for key in diccionario:
    print(key)



#  recorriendo diccionario con items para obtener clave y valores
for key, value in diccionario.items():
    print(f"la llave es: {key} y su valor es: {value}")