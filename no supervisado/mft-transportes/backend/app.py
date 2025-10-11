import os
from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import networkx as nx
import io
import base64
import joblib
import pandas as pd

# Importaciones de tu proyecto
from data import nodes, budgets
from graph import create_graph, find_shortest_path, get_path_details

basedir = os.path.abspath(os.path.dirname(__file__))
static_folder_path = os.path.join(basedir, 'static')
template_folder_path = os.path.join(basedir, 'templates')

app = Flask(__name__, static_folder=static_folder_path, template_folder=template_folder_path)

# --- CARGA DE MODELOS DE APRENDIZAJE NO SUPERVISADO (CLUSTERING) ---
KMEANS_MODEL = None
SCALER = None
try:
    KMEANS_MODEL = joblib.load(os.path.join(basedir, 'ruta_kmeans_model.pkl'))
    SCALER = joblib.load(os.path.join(basedir, 'ruta_scaler.pkl'))
    print("Modelo K-Means y Scaler cargados para Clustering.")
except FileNotFoundError:
    print("WARNING: Modelos de Clustering No Supervisado NO encontrados. Ejecute clustering_model.py")


@app.route('/')
def index():
    return render_template('index.html', nodes=nodes, budgets=budgets)

@app.route('/find_path', methods=['POST'])
def find_path():
    start_node = request.form.get('start_node')
    end_node = request.form.get('end_node')
    budget_key = request.form.get('budget')

    budget = budgets.get(budget_key)
    if not budget:
        return "Presupuesto no válido", 400

    G = create_graph()

    # --- 1. BÚSQUEDA DE RUTA RÁPIDA (DIJKSTRA por TIEMPO) ---
    shortest_path_nodes, total_time = find_shortest_path(G, start_node, end_node, weight='tiempo')
    path_details, total_cost, total_time_mins = get_path_details(G, shortest_path_nodes)

    route_type_display = 'Rápida'

    # --- 2. LÓGICA SIMPLE DE FALLBACK (Regla de Costo) ---
    if total_cost > budget:

        # Buscar la ruta económica
        cheapest_path_nodes, _ = find_shortest_path(G, start_node, end_node, weight='costo')

        path_details_cheapest, total_cost_cheapest, total_time_cheapest = get_path_details(G, cheapest_path_nodes)

        if total_cost_cheapest > budget:
            return render_template('result.html',
                                   start=nodes.get(start_node),
                                   end=nodes.get(end_node),
                                   error_message=f"No se encontró ninguna ruta que cumpla con su presupuesto (${budget}). La ruta más económica cuesta ${total_cost_cheapest}.")

        # Sobrescribe los resultados con la ruta económica
        shortest_path_nodes = cheapest_path_nodes
        total_time_mins = total_time_cheapest
        total_cost = total_cost_cheapest
        path_details = path_details_cheapest
        route_type_display = 'Económica'

    # --- 3. ASIGNACIÓN DE CLÚSTER (APRENDIZAJE NO SUPERVISADO) ---
    cluster_label = 'Clasificación No Disponible'
    if KMEANS_MODEL and SCALER:
        try:
            # Prepara SOLO las 2 features para K-Means: Costo, Tiempo
            kmeans_data = pd.DataFrame([[total_cost, total_time_mins]], columns=['Costo_Ruta', 'Tiempo_Min'])

            # Escala los datos y predice
            kmeans_data_scaled = SCALER.transform(kmeans_data)
            predicted_cluster = KMEANS_MODEL.predict(kmeans_data_scaled)[0]

            # Asigna una etiqueta legible
            CLUSTER_MAP = {
                0: "Lento / Económico (Clúster 0)",
                1: "Rápido / Medio (Clúster 1)",
                2: "Premium / Alta Demanda (Clúster 2)"
            }
            cluster_label = CLUSTER_MAP.get(predicted_cluster, f"Clúster Desconocido ({predicted_cluster})")

        except Exception as e:
            print(f"Error en Clustering K-Means: {e}")
            cluster_label = 'Error en Clasificación'

    # --- 4. DIBUJO DEL GRAFO ---
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, k=0.60, iterations=50)

    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue')
    nx.draw_networkx_labels(G, pos, font_size=10, font_family='sans-serif')
    nx.draw_networkx_edges(G, pos, edge_color='gray', width=1)

    if shortest_path_nodes:
        path_edges = list(zip(shortest_path_nodes, shortest_path_nodes[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', transparent=True)
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    plt.close()

    return render_template('result.html',
                           start=nodes.get(start_node),
                           end=nodes.get(end_node),
                           path_details=path_details,
                           total_cost=total_cost,
                           total_time=total_time_mins,
                           graph_image=image_base64,
                           route_type=route_type_display,
                           cluster=cluster_label)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
