import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15.- problemas graficos\\ingresos.csv")

# creando el grafico
sns.barplot(x = "fuente", y="ingresos", data = df)

total_de_ingresos = df["ingresos"].sum()
print(f"ingresos totales: {total_de_ingresos}")


# mostrando el grafico 
plt.show()
