lista = list(["hola", "roberto", 20])

cadena = "hola"
resultado = len(cadena)

# devuelve la cantidad de elementos a la lista
resultado = len(lista)

# agrega un elemento nuevo al final de la lista
lista.append("valor agregado")
print(lista)

# agrega un elemento nuevo en un indice especifico de la lista
lista.insert(1,"valor insertado")
print(lista)

# agregando varios elementos a la lista
lista.extend([False, 2026])
print(lista)


# eliminando un elemento de la lista por su indice
lista.pop(3)
print(lista)

# eliminando el ultimo elemento de la lista
# lista.pop(-1) 
# lista.pop(-1) # -1 para el ultimo, -2 para el penultimo hasta n... cantidad
# lista.pop(-2)
# lista.pop(-3)

# removiendo un elemento de la lista por su valor (de no estar lanzara un errors)
lista.remove("hola")
print(lista)

# elimina todos los elementos de la lista
# lista.clear
# print(lista)



lista2= [False, 12,  345, 12, 52 ,12 , 367 , True]
# ordena la lista por su valor (solo soporta booleanos y numeros) (con la variable reverse se invierte el orden)
lista2.sort(reverse=True)
print(lista2)


# invierte el orden de la lista sin ordenar por algun criterio en particular (igual solo soporta numeros y booleanos)
lista2.reverse()
print(lista2)