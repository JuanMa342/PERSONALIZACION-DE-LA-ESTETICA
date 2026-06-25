import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestras necesidades usando la librería "Seaborn".

La librería Seaborn permite ajustar el estilo general de los gráficos, incluyendo elementos cómo el tipo de cuadrícula y el 
fondo.
''')

# Estilo "dark" con ajuste de contexto
sns.set_theme(style="dark",palette="colorblind",context="talk")
data=sns.load_dataset("planets")
plt.figure(figsize=(12,6))
sns.histplot(data=data,x="year",hue="method",multiple="stack")
plt.show()