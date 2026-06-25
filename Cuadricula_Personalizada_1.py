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

# Estilo de Cuadrídula Blanca y Fondo con imagen
sns.set_theme(style="whitegrid")
data=sns.load_dataset("titanic")
cmap=ListedColormap(sns.color_palette("coolwarm",256).as_hex())
sns.kdeplot(data=data,x="age",y="fare",cmap=cmap,shade=True)
plt.show()