# forma no optima de sumar valores
# def suma(lista):
#     numeros_sumados = 0
#     for numero in lista:
#         numeros_sumados += numero
#     return numeros_sumados


# resultado = suma([5,6,7])





# forma optima de sumar valores
def suma(numeros):
    return sum([*numeros])

print(suma(1,2,3,4,5,6,7,8,9))


# lo mismo que la de arriba pero usando * como parametro (args) (si args esta como parametro no se podran agregar mas parametros despues del args, python no lo reconocera)
def suma_total(*numeros):
    return sum(numeros)


resultado = suma_total(1,2,3,4,5,6,7,8,9)
print(resultado)