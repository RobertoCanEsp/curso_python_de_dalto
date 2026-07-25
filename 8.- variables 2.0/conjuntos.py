# no es posible o por lo menos recomendable poner valores modificables en valores NO modificables
# creando un conjunto con set, (solo usando set() es posible crear un set vacio)
# conjunto = set()
conjunto = set(["dato 1", "dato 2"])

# metiendo un conjunto dentro de otro conjunto
conjunto1 = frozenset(["dato 1", "dato 2"])
conjunto2 = {conjunto1, "dato 3"}

print(conjunto2)


###  teoria de conjuntos
conjunto1 = {1,3,5,7}
conjunto2 = {1,3,7}

# verificar si es un subconjunto
resultado = conjunto2.issubset(conjunto1)
resultado = conjunto2 <= conjunto1

# verificar que sea un superconjunto
resultado = conjunto1.issuperset(conjunto2)
resultado = conjunto1 > conjunto2


# verificar si hay almenos un numero en comun
resultado = conjunto2.isdisjoint(conjunto1)


print(resultado)