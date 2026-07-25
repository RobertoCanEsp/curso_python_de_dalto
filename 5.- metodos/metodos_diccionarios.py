diccionario = {
    "nombre" : "roberto",
    "apellido" : "canizalez",
    "subs" : 0,
}

# nos devuelve un objeto dict_item
claves = diccionario.keys()
print(claves)


# obteniendo un elemento con get() (si no enconuentra nada el programa continua)
resultado = diccionario.get("nombre")
print(resultado)


# eliminando todo del diccionario 
# diccionario.clear()
print(diccionario)


# eliminando un elemento del diccionario
diccionario.pop("nombre")
print(diccionario)


# obteniendo un elemento dict_item iterable
resultado = diccionario.items()
print(resultado)

