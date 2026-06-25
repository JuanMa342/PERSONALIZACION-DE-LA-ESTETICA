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

# Tema blanco y paleta "Set 2"
sns.set_theme(style="white",palette="Set2")
data=sns.load_dataset("mpg")
sns.regplot(data=data,x="horsepower",y="mpg",scatter_kws={"s":50},line_kws={"color":"red"})
plt.show()