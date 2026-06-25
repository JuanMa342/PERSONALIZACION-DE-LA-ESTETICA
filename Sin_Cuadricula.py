import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestras necesidades usando la librería "Seaborn".

La librería Seaborn permite ajustar el estilo general de los gráficos, incluyendo elementos cómo el tipo de cuadrícula y el 
fondo.
''')

# Estilo sin cuadrícula y paleta "bright"
sns.set_theme(style="ticks",palette="bright")
data=sns.load_dataset("flights")
sns.lineplot(data=data,x="year",y="passengers",hue="month")
plt.show()