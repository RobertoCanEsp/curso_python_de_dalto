# uso de ciclo for
animales = ["gato", "perro", "loro", "delfin", "pez"]

for animal in animales:
    print(animal)
    
    
numeros = [1,23,45,345,775,634]
# recorriendo la lista de numero y sumarle 10 al valor
for numero in numeros:
    resultado = numero + 10
    print(resultado)
    
    
# recorriendo la lista de animales y numeros al mismo tiempo (solo hasta el numero de elementos de la lista mas pequeña)
for animal, numero in zip(animales, numeros):
    print(animal)
    print(numero) 
    

for num in range(4,12):
    print(num)
    
    


# forma no optima de recorrer una lista por su indice (no funciona en tuplas)
for num in range(len(numeros)):
    print(numeros[num])
    

# forma optima de recorrer una lista por su indice
for num in enumerate(numeros):
    print(f"el indice es: {num[0]} y el valor es: {num[1]}")
    

for i, num in enumerate(numeros):
    print(f"el indice es: {i} y el valor es: {num}")
    
    
# usando el else
for num in numeros:
    print(num)
else:
    print("termino el bucle")