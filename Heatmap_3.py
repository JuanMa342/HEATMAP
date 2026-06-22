import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Cargar el DataSet 'iris' de Seaborn
iris = sns.load_dataset('iris')
print(iris)

# Seleccionar sólo las columnas numéricas
numeric_columns = iris.select_dtypes(include=['float64','int64'])

# Calcular la matriz de correlación
correlation_matrix = numeric_columns.corr()

# Crear el Heatmap avanzado con la matriz de correlación
plt.figure(figsize=(10,8))
sns.heatmap(correlation_matrix,annot=True,fmt=".2f",cmap="coolwarm",linewidths=.5,linecolor='black',cbar_kws={'label':'correlacion'})

# Añadir títulos y etiquetas
plt.title('Matriz de Correlación del DataSet Iris')
plt.xlabel('características')
plt.ylabel('características')

# Mostrar el gráfico
plt.show()