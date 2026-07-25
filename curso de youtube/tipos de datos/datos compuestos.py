#Creando una lista (se puede modificar)
lista = ["dato 1","datos 2","dato ...",3,False]

# creando una tupla (no se puede modificar)
tupla= ("dato 1","datos 2","dato ...",3,False)

# esto es valido
print(lista[1])

#! esto no es valido
# print(tupla[1])

#creando un conjunto (set) (no se accede a elementos por incice y no almacena datos duplicados)
conjunto = { "dato 1","dato 2","dato ...",3,False, "dato 2"}
print(conjunto)

# !esto tampoco es valido
# print(conjunto[3])

# creando un diccionario (dict)
diccionario ={
    'nombre' : "Roberto",
    'apellido' : "canizalez",
    'esta_emocionado' : False,
    'altura' : 1.68,
    'duplicado' : False,
}

print(diccionario["altura"])