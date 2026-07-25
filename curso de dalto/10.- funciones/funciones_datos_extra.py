
# definiendo la funcion con un parametro opcional
def frase(nombre, apellido, adjetivo = "descuidado"):
    return f"hola {nombre} {apellido}, sos muy {adjetivo}"


# es importante saber el orden de los parametros
print( frase("roberto", "canizalez", "agradable") )

# o señalar cual es cual, pero debera ser a partir de la variable nombrada en adelante
print( frase( apellido = "canizalez", adjetivo = "agradable", nombre ="roberto" ) )
print( frase( "roberto" , adjetivo = "agradable", apellido = "canizalez" ) )

# demostracion de parametro opcional
print( frase("roberto", "canizalez") )
print( frase( "roberto", "canizalez", adjetivo = "" ) )
print( frase( "roberto", "canizalez", adjetivo = "prueba" ) )