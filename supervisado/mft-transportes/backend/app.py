import os
from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import networkx as nx
import io
import base64

from data import nodes, budgets
from graph import create_graph, find_shortest_path, get_path_details
from expert_system import ExpertSystem

basedir = os.path.abspath(os.path.dirname(__file__))

static_folder_path = os.path.join(basedir, 'static')
template_folder_path = os.path.join(basedir, 'templates')

app = Flask(__name__, static_folder=static_folder_path, template_folder=template_folder_path)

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
    
    expert_sys = ExpertSystem(budget)
    budget_category = expert_sys.inference_engine()

    G = create_graph()

    shortest_path_nodes, total_time = find_shortest_path(G, start_node, end_node, weight='tiempo')
    path_details, total_cost, total_time_mins = get_path_details(G, shortest_path_nodes)
    
    if total_cost > budget:
        cheapest_path_nodes, total_cost_cheapest = find_shortest_path(G, start_node, end_node, weight='costo')
        
        path_details_cheapest, total_cost_cheapest_value, total_time_cheapest = get_path_details(G, cheapest_path_nodes)
        
        if total_cost_cheapest_value > budget:
            return "Lo sentimos, no se encontró ninguna ruta que cumpla con su presupuesto. La ruta más económica tiene un costo de ${}".format(total_cost_cheapest_value)
        
        shortest_path_nodes = cheapest_path_nodes
        total_time_mins = total_time_cheapest
        total_cost = total_cost_cheapest_value
        path_details = path_details_cheapest
    
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, k=0.60, iterations=50)
    
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue')
    nx.draw_networkx_labels(G, pos, font_size=10, font_family='sans-serif')
    
    all_edges = nx.draw_networkx_edges(G, pos, edge_color='gray', width=1)
    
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
                           graph_image=image_base64)

if __name__ == '__main__':
    app.run(debug=True, port=5000)