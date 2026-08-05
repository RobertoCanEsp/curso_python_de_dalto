import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("15.- problemas graficos\\gases.csv")

# creando el grafico
sns.lineplot(x = "fecha", y="gases", data = df)

# plt.plot()

# mostrando el grafico 
plt.show()

