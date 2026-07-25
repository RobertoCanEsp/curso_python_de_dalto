
numeros = [32,54,71,53,44]


# encontrando el numero mayor de una lista (todos los elementos deben ser numeros)
numero_mas_alto = max(numeros)
print(numero_mas_alto)



# encontrando el numero mayor de una lista (todos los elementos deben ser numeros)
numero_mas_bajo = min(numeros)
print(numero_mas_bajo)


# redondeando a 2 decimales
numero = round(3.141692, 2)
print(numero)


# retornar bool -> 0 , vacio, false, ninguno / true -> un numero != de cero o datos no vacios
print( bool( tuple() ) ) # aqui da falso
print( bool( tuple(1,) ) ) # aqui da verdadero


# retorna true, si TODOS los valores son verdaderos
print( all([123, False, "simon"]) )

# summa todos los valores de un iterable (solo con numeros)
print( sum(numeros) )
