print("hello world")

if True:
    print("la condicion fue verdadera")
else:
    print("la condicion fue falsa")


#comentario de una linea


"""
comentario de 

varias 

lineas

        XD
"""


print( (10 + 10) * 3 )



# integer
edad = 123

# float
precio = 9.99

# string
nombre = "roberto"
nombreCompleto = """
    roberto
    canizalez espericueta
"""

# boolean
isAlive = True


a = 10
b = 3

suma = a + b                # 13
resta = a - b               # 7
multiplicacion = a * b      # 30 
division = a / b            # 3.333333333333333333333333333333333333333333333
division_entera = a // b    # 3
modulo = a % b              # 1
exponenciacion = a ** b     # 1000



igual = a == b          # false
diferente = a != b      # true
mayorQue = a > b        # true
menorQue = a < b        # false
mayor_o_igual = a >= b  # true
menor_o_igual = a <= b  # false


resultado_and = (a > 5) and (b < 5)
resultado_or = (a > 5) or (b < 5)
resultado_not = not (a > 5)



if False:
    print("condicion 1")
elif True:
    print("condicion 2")
elif True:
    print("condicion 3")
elif True:
    print("condicion 4")
else:
    print("default")
    
    
    
frutas = ["manzana","banana","naranja"]
for fruta in frutas:
    print(fruta)
    


contador = 0
while contador < 5:
    print(contador)
    contador += 1


    


contador = 0
while True:
    
    print(contador)
    contador += 1
    
    if contador == 5:
        break
    
    



for i in range(10):
    
    if i % 2 == 0:
        continue
    
    print(i)
    
    
    
    
    
    

def saludo():
    print("hola, mundo")
    
saludo()



def saludo2(nombre):
    print(f"hola, {nombre}")
    
saludo2("roberto")


def suma(a, b):
    return a + b

print( suma( 3, 4 ) )


cuadrado = lambda x : x ** 2
print(cuadrado(5))  




def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.


    Args:
        base (float): La base del rectángulo.
        altura (float): La altura del rectángulo.


    Returns:
        float: El área del rectángulo.
    """
    return base * altura


def suma_variable(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total


print(suma_variable(1, 2, 3))  # Imprime 6
print(suma_variable(4, 5, 6, 7))  # Imprime 22
