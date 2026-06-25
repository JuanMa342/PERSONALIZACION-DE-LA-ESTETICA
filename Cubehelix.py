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

# Paleta "cubehelix" y estilo sin fondo
sns.set_theme(style="ticks",palette="cubehelix")
data=sns.load_dataset("tips")
sns.histplot(data=data,x="total_bill",hue="sex",element="step")
plt.show()