# el profesor no pudo asistir el dia de hoy y le encargaron a los alumnos tomar nota de los que asistieron ese dia


def tomar_lista(alumnos):
    lista = []
    
    for num in range(alumnos):
        nombre = input(f"alumno[{num+1}] ingresa el nombre del alumno: ")
        edad = int(input(f"alumno[{num+1}] ahora ingresa su edad: "))
        
        lista.append( (nombre, edad) )
    
    lista.sort(key = lambda x : x[1])
    
    asistente = lista[0][0]
    profesor = lista[-1][0]
    
    return lista, asistente, profesor





alumnos = int( input("¿Cuantos alumnos asistieron hoy?"))

lista, asistente, profesor = tomar_lista(alumnos)

print ( lista )
print ( f"el asistente es: {asistente}" )
print ( f"el profesor es: {profesor}" )
