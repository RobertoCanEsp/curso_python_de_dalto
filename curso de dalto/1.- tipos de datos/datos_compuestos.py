
#Creando una lista (se puede modificar)
lista = ["dato 1", "datos 2", "dato ...", 3, False]


# creando una tupla (no se puede modificar)
tupla = ("dato 1", "datos 2", "dato ...", 3, False)


# esto es valido
lista[1] = "dato 2 modificado"

#! esto NO es valido
# tupla[1] = "dato 2 modificado"



# creando un conjunto (set) (no se accede a elementos por indice y no almacena datos duplicados)
conjunto = { "dato 1","dato 2","dato ...",3,False, "dato 2"}
print(conjunto)

# se puede volver a declarar (y las tuplas tambien), pero no es modificable (igual que las tuplas)

# esto es valido
conjunto = { "test XD"}

#! esto NO es valido
# conjunto[0] = "test XD"

# !esto TAMPOCO es valido
# print(conjunto[3]) -> no puede acceder al elemento



# creando un diccionario (dict) (es un json)
diccionario ={
    'nombre'  : "Roberto",
    'apellido' : "canizalez",
    'esta_emocionado' : False,
    'altura': 1.68,
    'duplicado' : False
}

print(diccionario["altura"])