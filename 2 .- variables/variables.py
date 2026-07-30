# definir una variable
nombre = "mario"
nombre = "roberto"


# definiendo una variable con cammel case
nombreCompletoCammelCase = ""

# definiendo una variable con snake case (recomendado por python)
nombre_completo_snake_case = ""


# imprimir la variable en consola
print(nombre)


# definimos una nueva variable
numero = 10
numero += 3
numero -= 1

# imprimimos la segunda variable en consola
print(numero)


# concatenar con +
bienvenida = "Hola " + nombre +" bienvenido"

del bienvenida # permite borrar variables y liberar memoria
del nombreCompletoCammelCase
del nombre_completo_snake_case

# concatenar con f-strings
bienvenida = f"Hola {nombre} bienvenido, tu numero es: {numero}"

# borrar la variable nombre
del nombre

print(bienvenida)


# operadores de pertenencia (in / not in)

# buscamos ROBERTO en la cadena bienvenida
print("ROBERTO" in bienvenida) #FALSE, porque es casesensitive 

# verifica que no este ROBERTO en la cadena bienvenida
print("ROBERTO" not in bienvenida) #true, porque no existe en bienvenida
 
 
 