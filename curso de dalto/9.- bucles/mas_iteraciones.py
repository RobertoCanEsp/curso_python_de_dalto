frutas = ["banana", "manzana", "piña", "durazno", "sandia", "mango", "naranja"]


for fruta in frutas:

    # evitando una fruta
    if fruta == 'durazno':
        print(f"{fruta}, no la comere")
        continue

    print(f"me comere la: {fruta}")
    
    if fruta == 'sandia':
        break

else:
    print("fin del ciclo")

print("fin del bucle")


numeros = [1,2,3,4,5,6,7,8,9]

# for en una sola linea de codigo
numeros_duplicados = [x*2 for x in numeros]
print(numeros_duplicados)