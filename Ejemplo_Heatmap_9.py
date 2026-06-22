import seaborn as sns
import matplotlib.pyplot as plt

print('''
El HEATMAP es una representación de datos en la que los valores individuales contenidos en una matriz se representan 
mediante colores.
Este tipo de Visualizaciones lo que nos van a mostrar es una matriz en donde lo mas importante es el color, también son 
llamadas "Mapa de Calor" porque nos muestran cómo va variando con una escala similar a una escala de calor.
Útil para visualizar matrices de correlación, matrices de confusión, y cualquier otro tipo de datos tabulares donde la 
intensidad del color puede proporcionar una rápida interpretación visual.
''')

# Importar el DataSet correspondiente
glue = sns.load_dataset("glue").pivot(index="Model",columns="Task",values="Score")
print(glue)

# Ejemplo de Heatmap
ax=sns.heatmap(glue,annot=True)
ax.set(xlabel="",ylabel="")
ax.xaxis.tick_top()
plt.show()

print('''
Se utilizan métodos en el "matplotlib.axes.Axes" objeto para modificar la gráfica.
''')