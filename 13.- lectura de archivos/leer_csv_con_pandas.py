import pandas as pd
# print( type(pd) )

df = pd.read_csv("13.- lectura de archivos\\csv.csv")
df2= pd.read_csv("13.- lectura de archivos\\csv.csv")
print( df )

# ordenando por edad
dt_order = df.sort_values("edad")

# ordenando de forma descendente
dt_order = df.sort_values("edad",ascending=False)

# concatenando 2 data frame
dt_concat = pd.concat([df,df2])

# accediendo a la primera fila con head()
primera_fila = df.head(1)

# accediendo a las primeras 3 filas con head()
primera_fila = df.head(3)

# accediendo a las ultimas 3 filas con tail()
ultimas_filas = df.tail(3)

print( primera_fila )
print( ultimas_filas )

# accediendo a la cantidad de filas y columnas con shape
filas_y_columnas_totales = df.shape
print(filas_y_columnas_totales)

filas_totales = filas_y_columnas_totales[0]
columnas_totales = filas_y_columnas_totales[1]

# lo mismo pero con desempaquetado
filas_totales, columnas_totales = df.shape

# obteniendo data estadisticas del detaframe

df_info = df.describe()
print(df_info)


# accediendo a la edad de la fila 2 con loc
elemento_especifico_loc = df.loc[2,"edad"]
print(elemento_especifico_loc)

# accediendo a la edad de la fila 2 con iloc
elemento_especifico_loc = df.iloc[2,2]
print(elemento_especifico_loc)


# accediendo a todos los apellidos con iloc 
apellidos = df.iloc[ : , 1 ]
print(apellidos)

# accediendo a la fila 3 con loc / iloc
fila_3 = df.loc[ 2 , : ]
fila_3 = df.iloc[ 2 , : ]
print(fila_3)


# accediendo a filas con edad mayor a 30
mayor = df.loc[ df["edad"] > 30 , : ]
print(mayor)

# print( dt_order )