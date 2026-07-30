# Practica autonoma de python
# objetivo:consolidar los conocimientos obtenidos y estudiados hasta el memento de la carpeta num 12
#  - se permite consultar desde esa carpeta hasta la primera,
#  - NO se permite consultar youtube o el propio video de dalto


# voy a hacer una calculadora que tenga las opciones basicas:
# - sumar
# - restar
# - multiplicar
# - dividir

# ===== funciones ============
import interface.menu as myInterface 
import logic.calcs as myLogic 




    
# ===== fin funciones ========

print("Bienvenido, a la termi-cal ( termi(nal) - cal(culadora) ) XD")

working = True

while working :

    selection = myInterface.interface()


    if selection == 0:
        working = False
        print("adios Pa.")
    else:
        dato_1 = int( input("ingresa el primer numero: ") )
        dato_2= int( input("ingresa el segundo numero: ") )
        myLogic.calcular( dato_1, dato_2, selection ) 






