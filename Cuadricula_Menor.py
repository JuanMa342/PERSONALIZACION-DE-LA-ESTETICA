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

# Paleta "viridis" y estilo con cuadrícula menor
sns.set_theme(style="whitegrid",palette="viridis")
data=sns.load_dataset("exercise")
sns.barplot(data=data,x="diet",y="pulse",hue="time")
plt.show()