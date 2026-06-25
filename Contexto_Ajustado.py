import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestras necesidades usando la librería "Seaborn".

La librería Seaborn permite ajustar el estilo general de los gráficos, incluyendo elementos cómo el tipo de cuadrícula y el 
fondo.
''')

# El contexto ajusta la escala de los elementos gráficos para diferentes contextos de presentación: paper, methods, talk, y poster.
sns.set_context("talk")

# Crear un gráfico de Línea
flights = sns.load_dataset("flights")
sns.lineplot(data=flights,x="year",y="passengers",hue="month")
plt.show()