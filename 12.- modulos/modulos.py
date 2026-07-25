import modulo_saludar as mdl
from modulo_saludar import saludar, saludo_xd
# from modulo_saludar import * # importar todo a la vgr (esto no es buena practica)


# importar algo de una subcarpeta
import otras_funciones.modulo_en_otro_lugar as testeoXD
from otras_funciones.modulo_en_otro_lugar import test

# importar algo de una carpeta superior
import sys

print(sys.path)
sys.path.append("D:\\Proyectos\\Cursos y practicas\\python\\curso de dalto\\modulo_externo")

import prueba as testeos


print(testeos.prueba())


print(mdl.saludar("adriana"))

print(saludar("test"))

# para ver las propiedades y metodos de el namespace
print(dir(mdl))