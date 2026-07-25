
# creando una funcion simple
def saludar():
    print("hola tu")

# usando la funcion 
saludar()





# crear una funcion que tenga parametros
def te_saludo(nombre, genero):
    if genero == 1:
        adjetivo = "reina"
    else:
        adjetivo = "rey"
        
    print(f"hola {nombre} mi {adjetivo}, ¿como estas?")
    
    
te_saludo("roberto", 0)
te_saludo("michelle", 1)





#  crear una funcion que retorne valores
def crear_contra(num):
    chars = "zxcvbnmasdfghjkl"
    
    num_entero = str(num)
    num = int(num_entero[0])
    
    c1 = num - 1
    c2 = num - 2
    c3 = num - 5
    c4 = num - 9
    
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{chars[c4]}{num_entero*2}"
    return contraseña,num
    

# desempaquetando la funcion
contraseña,numero = crear_contra(23)

# mostrando los datos obtenidos
print(f"la contraseña generada fue: {contraseña}")
print(f"el numero usado fue: {numero}")