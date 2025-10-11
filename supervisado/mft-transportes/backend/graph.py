import networkx as nx
from data import edges, nodes

def create_graph():
    G = nx.Graph()
    G.add_nodes_from(nodes.keys())
    G.add_edges_from(edges)
    return G

def find_shortest_path(graph, start_node, end_node, weight='tiempo'):
    try:
        path = nx.dijkstra_path(graph, source=start_node, target=end_node, weight=weight)
        path_cost = nx.dijkstra_path_length(graph, source=start_node, target=end_node, weight=weight)
        return path, path_cost
    except nx.NetworkXNoPath:
        return None, None

def get_path_details(graph, path):
    path_details = []
    total_cost = 0
    total_time = 0
    if not path:
        return path_details, total_cost, total_time

    for i in range(len(path) - 1):
        origin = path[i]
        destination = path[i+1]
        edge_data = graph.get_edge_data(origin, destination)
        
        costo = edge_data.get('costo', 0)
        tiempo = edge_data.get('tiempo', 0)
        
        path_details.append({
            'origin': nodes.get(origin),
            'destination': nodes.get(destination),
            'costo': costo,
            'tiempo': tiempo
        })
        total_cost += costo
        total_time += tiempo
    
    return path_details, total_cost, total_time