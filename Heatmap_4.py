import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

# Cargar el DataSet 'titanic' de Seaborn
titanic = sns.load_dataset('titanic')

# Preprocesar el DataSet
titanic = titanic.dropna(subset=['age','sex','embarked'])

# Convertir variables categóricas a numéricas
titanic['sex'] = titanic['sex'].map({'male':0,'female':1})
titanic['embarked'] = titanic['embarked'].map({'C':0,'Q':1,'S':2})

# Definir las características y las variables objetivos
X = titanic[['pclass','sex','age','sibsp','parch','fare','embarked']]
y = titanic['survived']

# Dividir el DataSet en entrenamiento y prueba
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.3,random_state=42)

# Entrenar un modelo de regresión Logística
model = LogisticRegression(max_iter=1000)
model.fit(X_train,y_train)

# Realizar predicciones
y_pred = model.predict(X_test)

# Calcular la matriz de confusión
conf_matrix = confusion_matrix(y_test,y_pred)

# Crear el Heatmap avanzado con la matriz de confusión
plt.figure(figsize=(8,6))
sns.heatmap(conf_matrix,annot=True,fmt="d",cmap="Blues",linewidths=.5,linecolor='black',cbar_kws={'label':'Número de Casos'},xticklabels=['No Sobrevivió','Sobrevivió'],yticklabels=['No Sobrevivió','Sobrevivió'])

# Añadir Títulos y Etiquetas
plt.title('Matriz de Confusión del Modelo de Regresión Logística')
plt.xlabel('Predicción')
plt.ylabel('Realidad')

# Mostrar el Gráfico
plt.show()

print('''
Este es un Modelo Predictivo. Este es un Modelo que Predice si las personas sobrevivieron o no al Titanic, y lo que 
queremos ver es el resultado de ese modelo si fue correcta la predicción ó no.
De los que dijimos que "No Sobrevivieron" en la Predicción, 107 No Sobrevivieron en la realidad y 28 si Sobrevivieron en la 
realidad.
De los que dijimos que "Sobrevivieron" en la predicción, 15 No Sobrevivieron en la realidad y 64 Si Sobrevivieron en la 
realidad.
Cuánto mas cercano sean los pares "No Sobrevivió (en la Predicción) - No Sobrevivió (en la Realidad)" y "Sobrevivió 
(en la Predicción) - Sobrevivió (en la Realidad)" a 100 ó a un color oscuro, significa que nuestro modelo de Predicción es más 
certero. Y cuanto mas chico sea el número ó mas claro sea el color de los pares "Sobrevivió (en la Predicción) - No Sobrevivió 
(en la Realidad)" y "No Sobrevivió (en la Predicción) - Sobrevivió (en la Realidad)" significa que nuestro modelo predictivo esta 
siendo acertado o está errando lo menor posible. 
''')