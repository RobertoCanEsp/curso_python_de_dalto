frase = input("insert text XD: ")

cantidad_palabras = len(frase.split(" "))

if cantidad_palabras > 120:
    print("no voy a calcular eso")

else:
    print(f"dijiste {cantidad_palabras} y tardarias {cantidad_palabras / 2} segundos en decirlo")
    print(f"dalto lo diria en {cantidad_palabras / 2 * 1.2} segundos en decirlo")
    