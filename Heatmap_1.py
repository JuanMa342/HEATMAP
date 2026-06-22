import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a utilizar el DataSet "flights" de Seaborn para crear un Heatmap que muestre el número de pasajeros por mes 
y por año.
''')

# Cargar el DataSet 'flights' de Seaborn
flights = sns.load_dataset('flights')
print(flights)

# Crear una tabla pivote con los datos de vuelos
flights_pivot = flights.pivot(index='month',columns='year',values='passengers')
print(flights_pivot)

# Crear el Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(flights_pivot,annot=True,fmt="d",cmap="YlGnBu")

# Añadir Título
plt.title('Número de Pasajeros por Mes y Años')

# Mostrar el gráfico 
plt.show()

print('''
Entonces el análisis que hacemos del gráfico es que a medida que avanzan los años crecen la cantidad de pasajeros 
pero que también durante el mismo año siempre hay momentos en los que hay mayor cantidad de vuelos.

"flights_pivot=flights.pivot('month','year','passengers')" esta table pivote reorganiza los datos para que las filas 
representen meses y las columnas representen años, con los valores de pasajeros en las celdas.

"annot=True" muestra los valores en cada celda.

"fmt="d"" es el formato de los números (enteros).

"cmap="YlGnBu"" es el Colormap (escala de colores).
''')