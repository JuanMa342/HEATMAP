import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a personalizar el Heatmap y añadir más configuraciones para un análisis más detallado.
''')

# Cargar el DataSet 'flights' de Seaborn
flights = sns.load_dataset('flights')
print(flights)

# Crear una tabla pivote con los datos de vuelos
flights_pivot = flights.pivot(index='month',columns='year',values='passengers')
print(flights_pivot)

# Crear un Heatmap avanzado con personalización adicional
plt.figure(figsize=(12,9))
sns.heatmap(flights_pivot,annot=True,fmt="d",cmap="coolwarm",linewidths=.5,linecolor='black',cbar_kws={'label':'Número de Pasajeros'})

# Añadir Título y Etiquetas
plt.title('Número de Pasajeros por Mes y Años (Personalizado)')
plt.xlabel('Año')
plt.ylabel('Mes')

# Mostrar el gráfico 
plt.show()

print('''
Entonces el análisis que hacemos del gráfico es que a medida que avanzan los años crecen la cantidad de pasajeros 
"linewidths=.5" añade líneas entre las celdas con un ancho de 0.5.
"linecolor='black'" define el color de las líneas.
"cbar_kws={'label':'Número de Pasajeros'}" Añade una etiqueta a la barra de color.
''')