

numeros = [1,2,3,4,5,6,7,8,9]

# crea una funcion anonima lambda (no esta asociada a nada), si necesitas realizar mas de una accion la funcion lambda ya no esta recomendada
funcion_lambda = lambda x : x * 2 # y para usarla la funcion esta contenida en la variable

print( funcion_lambda(3) )



# creando una funcion que diga si es par o inpar
def par_impar(num):
    if(num % 2 == 0):
        return True
    
    return False



# usando filter con una funcion comun
numeros_pares = filter(par_impar, numeros)


# haciendo lo mismo que arriba pero con lambda
numeros_pares = filter(lambda numero : numero % 2 == 0, numeros)


print( list(numeros_pares))
