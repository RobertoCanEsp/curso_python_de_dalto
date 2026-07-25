frase = input("di algo pibe:")

palabras_separadas = frase.split(" ")
cantidad_de_palabras = len(palabras_separadas)

print(f'Dijiste {cantidad_de_palabras} palabras, y tardarias {cantidad_de_palabras/2} segundos en decirlo')
print(f'Dlto lo diria en {cantidad_de_palabras/(2*1.3)} segundos en decirlo')

if len(cantidad_de_palabras) > 120:
    print("tampoco te pedi el antiguo testamento")