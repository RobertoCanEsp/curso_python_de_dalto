# 2 listas, una con nombres y otra con apellidos

nombre = ["lucas", "matias", "santi", "pedro", "roberto"]
apellidos = ["dalto","zing","hierro","sodio","rojo"]

# registrar esta informacion en un txt en forma optima

with open("14.- resolviendo problemas\\nombres_y_apellidos.txt", "w") as arch:
    arch.writelines("los datos son: \n\n")
    [arch.writelines(f"nombre: {n} \napellido: {a}\n ----------\n") for n,a in zip(nombre,apellidos)]