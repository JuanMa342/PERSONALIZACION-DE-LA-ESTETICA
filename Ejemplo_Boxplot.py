import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestrs necesidades usando la librería "Seaborn".
''')

# Ejemplo Boxplot
sns.set_theme(style="whitegrid",palette="bright")
data = sns.load_dataset("iris")
sns.boxplot(data=data,x="species",y="sepal_length")
plt.show()