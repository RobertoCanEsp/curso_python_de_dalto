import re

texto = """

hola maestro, como se encuentra el dia de hoy
linua 2 de texto 2. -numero
ultima linea ahora si
34515

"""


# busqueda simple
resultado = re.search("hola", texto)
resultado = re.findall("L", texto, flags=re.IGNORECASE)



#busqueda con expresiones regulares
# \d -> digitos numericos del 0-9
resultado = re.findall(r"\d", texto)

# \D -> TODO MENOS digitos numericos del 0-9
resultado = re.findall(r"\D", texto)

# \w -> caracteres alfanumericos del a-z A-Z 0-9
resultado = re.findall(r"\w", texto)

# \W -> TODO MENOS caracteres alfanumericos del a-z A-Z 0-9 _
resultado = re.findall(r"\W", texto)

# \s -> espacios en blanco -> espacios, tabs, saltos de linea
resultado = re.findall(r"\s", texto)

# \S -> TODO MENOS espacios en blanco -> espacios, tabs, saltos de linea
resultado = re.findall(r"\S", texto)

# \n -> saltos en linea
resultado = re.findall(r"\n", texto)

# . -> TODO MENOS saltos en linea
resultado = re.findall(r".", texto)

#\ -> cancelar caracteres especiales, cancelando la funcion de punto y buscando puntos
resultado = re.findall(r"\.", texto)

# armando una cadena que busque un numero, seguido de un punto y un espacio
resultado = re.findall(f"\d\.\s",texto)

# buscando el principio de una linea (^ (con alt + 94 ))
# ^ -> buscar el contenido de una sola linea
resultado = re.findall(f'^',texto)


resultado = re.findall(f'^linua',texto,flags=re.M)

# $ -> buscando el final de una linea
resultado = re.findall(f'$',texto,flags=re.M)
resultado = re.findall(f'hoy$',texto,flags=re.M)

# {n} -> busca n cantidad de veces el valor de la izquierda
resultado = re.findall(r'\d{2}\s',texto)
resultado = re.findall(r'\d{2}',texto)

# {n,m} -> al menos n, como maximo M
resultado = re.findall(r'(ab){2,4}',texto)

#  | -> busca una cosa o la otra
resultado = re.findall(r"\d{2,4}|hola",texto)

print(resultado)