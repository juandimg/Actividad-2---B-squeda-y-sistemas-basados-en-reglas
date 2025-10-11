# ml_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib # Necesario para guardar/cargar modelos

# 1. Cargar el Dataset
df = pd.read_csv('rutas_dataset.csv')

# 2. Definir Features (X) y Target (y)
X = df[['Costo_Ruta', 'Tiempo_Min', 'Presupuesto_Usuario']]
y = df['Decision_Final']

# 3. Dividir y entrenar el Árbol de Decisión
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
model = DecisionTreeClassifier(criterion='entropy', max_depth=5, random_state=42)
model.fit(X_train, y_train)

# 4. Mostrar Precisión y Guardar el Modelo
precision = model.score(X_test, y_test)
print(f"Modelo de Árbol de Decisión entrenado con precisión: {precision:.2f}")

# Guarda el modelo para que app.py lo use
joblib.dump(model, 'ruta_decision_model.pkl')
print("Modelo guardado como 'ruta_decision_model.pkl'")

# NOTA: Debes ejecutar este archivo (python ml_model.py) una vez ANTES de correr app.py
