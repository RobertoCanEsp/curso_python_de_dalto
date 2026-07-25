# creando una funcion que muestre la serie fibonacci entre 0 al numero dado

def fibonacci(numero):
    a, b = 0, 1
    
    lista = []
    for i in range(numero):
        if b > numero: 
            return lista
        else:
            lista.append(b)
            a, b = b, a + b
            
            
resultado = fibonacci(1000)
print(resultado)