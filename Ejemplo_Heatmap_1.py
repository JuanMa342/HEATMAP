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
sns.heatmap(glue)
plt.show()

print('''
Se le pasa un "DataFrame" a un gráfico coníndices cómo etiquetas de fila / columna.
Acá tenemos un gráfico básico en donde muestra la matriz de datos con colores que representan la intensidad de los valores; 
Cuánto más oscuro más cercano a 0 y cuánto mas claro el color mas cercano a 100 y así vemos cómo se relacionan las variables 
de forma proporcional ó inversamente proporcional.
''')