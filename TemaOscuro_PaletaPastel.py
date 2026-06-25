import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestrs necesidades usando la librería "Seaborn".
''')

# Tema Oscuro y Paleta Pastel
sns.set_theme(style="dark",palette="pastel")
data=sns.load_dataset("penguins")
sns.violinplot(data=data,x="species",y="bill_length_mm",hue="sex",split=True)
plt.show()