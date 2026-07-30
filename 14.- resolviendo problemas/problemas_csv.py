# cambiar el tipo de dato de una columna

import pandas as pd
df = pd.read_csv("13.- lectura de archivos\\csv.csv")

# convertir a string los datos de una columna
df["edad"] = df["edad"].astype(str)

# mostrar el tipo de dato del primer elemento de la columna edad
print( type( df["edad"][0] ) )

# remplazando los datos "baltierra" por "valtierra"
df["apellido"] = df["apellido"].replace("baltierra", "valtierra", inplace=True)
print(df)

# eliminar filas con datos faltantes
df = df.dropna()
print(df)

# eliminar filas repetidas
df = df.drop_duplicates()
print(df)

# creando un dsv con el dataframe en resultante (limpio)
df.to_csv("13.- lectura de archivos\\datos_limpios.csv")
