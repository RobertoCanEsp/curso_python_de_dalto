import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15.- problemas graficos\\dispersion.csv")

# creando el grafico
sns.scatterplot(x = "tiempo", y="dinero", data = df)

# mostrando el grafico 
plt.show()
