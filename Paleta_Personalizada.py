import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestras necesidades usando la librería "Seaborn".

La librería Seaborn permite ajustar el estilo general de los gráficos, incluyendo elementos cómo el tipo de cuadrícula y el 
fondo.
''')

# Paleta de Colores Personalizada
custom_palette = sns.color_palette(["#ff9999","#66b3ff","#99ff99","#ffcc99"]) # Código de los colores a usar en la Paleta Personalizada
sns.set_theme(palette=custom_palette)
data=sns.load_dataset("diamonds")
sns.scatterplot(data=data,x="carat",y="price",hue="cut")
plt.show()