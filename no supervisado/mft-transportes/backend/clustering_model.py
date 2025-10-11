import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import joblib
import matplotlib.pyplot as plt

# 1. Carga de los Datos
DATASET_FILE = 'comportamiento_rutas.csv'
try:
    # IMPORTANTE: Usamos comment='#' para ignorar las líneas de descripción de clústeres.
    df = pd.read_csv(DATASET_FILE, comment='#')
    print(f"Dataset '{DATASET_FILE}' cargado con {len(df)} filas.")
except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{DATASET_FILE}'. Asegúrate de crearlo.")
    exit()

# 2. Selección de Features (Costo y Tiempo son las variables de agrupamiento)
# La columna 'Demanda_Diaria' se deja fuera del entrenamiento, solo es contexto.
X = df[['Costo_Ruta', 'Tiempo_Min']]

# 3. Preprocesamiento: Escalamiento de Datos
# K-Means es sensible a la escala, por lo que es esencial normalizar.
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Desarrollo del Modelo K-Means (K=3)
K = 3 # Asumimos 3 tipos de perfiles de ruta
# n_init=10 para asegurar un buen resultado en la inicialización
kmeans = KMeans(n_clusters=K, random_state=42, n_init=10)
kmeans.fit(X_scaled)

# 5. Asignación de Clústeres y Persistencia
df['Cluster'] = kmeans.labels_

# Guardar el modelo de escalado y el modelo K-Means
joblib.dump(scaler, 'ruta_scaler.pkl')
joblib.dump(kmeans, 'ruta_kmeans_model.pkl')

print("\n--- Resultados del Agrupamiento K-Means ---")
print(f"Modelos (Scaler y K-Means) guardados como 'ruta_scaler.pkl' y 'ruta_kmeans_model.pkl'.")
print("Conteo de rutas por clúster:")
print(df['Cluster'].value_counts())

# 6. Visualización
plt.figure(figsize=(10, 6))
plt.scatter(df['Costo_Ruta'], df['Tiempo_Min'], c=df['Cluster'], cmap='viridis', s=60, alpha=0.7)
centers = scaler.inverse_transform(kmeans.cluster_centers_)
plt.scatter(centers[:, 0], centers[:, 1], c='red', s=300, marker='X', label='Centroides')

plt.title(f'Agrupamiento K-Means de Rutas (K={K})')
plt.xlabel('Costo de la Ruta')
plt.ylabel('Tiempo de la Ruta (Min)')
plt.legend()
plt.grid(True)
plt.show()
