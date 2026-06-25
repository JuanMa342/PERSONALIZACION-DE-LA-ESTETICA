import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a ver cómo personalizar estéticamente nuestro gráficos en Seaborn. Vamos a hacer gráficos 100% 
personalizados en función de nuestrs necesidades usando la librería "Seaborn".
''')

print('''
Podemos personalizar los colores de nuestros gráficos utilizando las paletas predefinidas de Seaborn ó creando 
nuestras propias paletas. Algunas paletas comunes son: demuted, pastel, bright, y colorblind.
''')

# Visualizar la gama de colores dentro de una paleta de colores
sns.color_palette('cubehelix')

# List of Seaborn Palette names
palettes = ["deep","muted","bright","pastel","dark","colorblind","Blues","BuGn","BuPu","GnBu",
            "Greens","Greys","Oranges","OrRd","PuBu","PuBuGn","PuRd","Purples","RdPu","Reds",
            "YlGn","YlGnBu","afmhot","autumn","binary","bone","cool","copper","cubehelix","flag",
            "gist_earth","gist_gray","gist_heat","gist_ncar","gist_rainbow"]

# Plot all the palettes
n = len(palettes)
fig,axes = plt.subplots(ncols=1,nrows=n,figsize=(8,2*n),dpi=80)
for ax,palette in zip(axes,palettes):
    colors = sns.color_palette(palette)
    n_colors = len(colors)
    ax.imshow([colors],aspect='auto')
    ax.set_xticks(range(n_colors))
    ax.set_xticklabels(range(1,n_colors+1))
    ax.set_yticks([])
    ax.set_title(palette,fontsize=12,pad=5)

plt.tight_layout()
plt.show()

print('''
Hay muchas paletas de colores para usar en gráficos en Python mediante la biblioteca "Matplotlib" y 
"Pyplot".
''')