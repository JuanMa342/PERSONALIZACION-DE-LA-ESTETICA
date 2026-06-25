import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestrs necesidades usando la librería "Seaborn".
''')

print('''
Seaborn proporciona varios temas predefinidos que podemos usar para cambiar la apariencia de nuestros gráficos. Los temas 
disponibles son: darkgrid, whitegrid, dark, white y ticks.
''')

# Establecer el tema
sns.set_theme(style="darkgrid")

# Crear un gráfico de dispersión
data = sns.load_dataset("tips")
sns.scatterplot(data=data,x="total_bill",y="tip",hue="day")
plt.show()