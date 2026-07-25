# creando las listas
frutas = ["banana", "manzana", "ciruela", "pera", "naranja", "granada", "durazno"]
cadena = "hola roberto"
numeros = [2,5,8,10]

# evitando una fruta con la sentencia continue 
for fruta in frutas:
    if fruta == "granada":
        continue
    print(f"comere la fruta: {fruta}")
    
    
    
# evitando que la bucle siga ejecutandose (el else tampoco se ejecuta)
for fruta in frutas:
    print(f"comere la fruta: {fruta}")
    if fruta == "pera":
        break
else:
    print("fin del bucle")
    
    
    # recorrer una cadena de texto
for letra in cadena:
    print(letra)
    

# for en una sola linea de codigo (duplicamos los numeros)
numeros_duplicados = [x*2 for x in numeros]
print(numeros_duplicados)
    
