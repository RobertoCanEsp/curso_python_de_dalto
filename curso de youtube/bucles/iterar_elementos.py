animales = {"gato", "perro", "loro", "cocodrilo"}
numeros = {52,16,14,25}


# recorriendo la conjuntos de animales
for animal in animales:
    print(animal)

    
# recorriendo la conjuntos de numeros y multiplicando cada valor por 10
for numero in numeros:
    print(numero*10)
    
    
for numero, animal in zip(numeros,animales):
    print(animal)
    print(numero*10)

    
# forma no optima de recorer una conjuntos con su indice (NO FUNCIONA, DA ERROR)
# for num in range(len(numeros)):
    # print(numeros[num])

    
# forma correcta de recorrer una conjuntos con su indice
for num in enumerate(numeros):
    indice = num[0]
    valor = num[1]
    print(f'el indice es: {indice} y el valor es: {valor}')

    
# usando el for/else
for num in numeros:
    print(num)
else:
    print("fin bucle")    
    
# todo lo anterior funciona con listas y tuplas tambien


