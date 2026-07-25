
# verifica que el numero sea primo o no
def es_primo(numero): # 🤠
    
    for i in range(2, numero - 1):
        
        if numero % i == 0:
            return False
        
    return True


def primos_hasta(numero): # primos hasta la sangre 🤠🤠🤠
    list = []
    
    for i in range(3,numero+1):
        if es_primo(i) == True:
            list.append(i)

    return list 


resultado = es_primo(13)
print(resultado)

resultado = primos_hasta(30)
print(resultado)