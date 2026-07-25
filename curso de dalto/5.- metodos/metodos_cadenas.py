cadena1 = "Hola soy Roberto"
cadena2 = "Bienvenido joven"
cadena3 = "123456789"
cadena4 = "loremIpsum"
cadena5 = "Hola,soy,Roberto"

# dir muestra todo los metodos posibles para el tipo de dato
print( dir(cadena1) )


# convierte toda la cadena a mayuscula
resultado = cadena1.upper()

# convierte toda la cadena a minuscula
resultado = cadena1.lower()

# primera letra mayuscula
resultado = cadena1.capitalize()



# buscar una cadena en otra cadena y devuelve el indice de la cadena (retorna -1 si no hay coincidencias)
resultado = cadena1.find("soy") # la va a encontrar
# resultado = cadena1.find("Soy") #! no lo va a encontrar 


# busca una cadena dentro de otra y en cado de no encontrar coincidencia lanza una exepcion
resultado = cadena1.index("o") # aqui no va a fallar
# resultado = cadena1.index("h") #! aqui si va a fallar 



# si la cadena contiene solo numeros devuelve true, caso contrario devuelve false
resultado = cadena3.isnumeric()


# si es alfanumerico devuelve true, casa coso contrario devuelve falso
resultado = cadena4.isalpha()


# cuenta la cantidad de coincidencias
resultado = cadena1.count("o")


# contamos cuantos caracteres tiene una cadena
resultado = len(cadena1)


# verifica si la cadena empieza con otra cadena dada, si es cumple devuelve true
resultado = cadena1.startswith("Hola")

# verifica si la cadena termina con otra cadena dada, si es cumple devuelve true
resultado = cadena1.endswith("Hola")


# remplaza un pedazo de la cadena dada, por otra cadena dada, en caso de no encontrar coincidencia entonces no cambia nada
resultado = cadena1.replace("hola", "saludos")

# separa la cadena con la cadena que le pasemos, y retorna una lista
resultado = cadena5.split(",")


print(resultado)