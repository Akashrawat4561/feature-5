import osmnx as ox
import networkx as nx

def load_graph(place_name):
    G = ox.graph_from_place(place_name, network_type='drive')
    return G

def compute_route(G, start_lat, start_lon, end_lat, end_lon, blocked_edges):
    G_working = G.copy()
    for u, v, key in blocked_edges:
        if G_working.has_edge(u, v, key):
            G_working.remove_edge(u, v, key)

    start_node = ox.distance.nearest_nodes(G, start_lon, start_lat)
    end_node = ox.distance.nearest_nodes(G, end_lon, end_lat)

    try:
        route = nx.shortest_path(G_working, start_node, end_node, weight='length')
        return route
    except nx.NetworkXNoPath:
        return None

def route_to_geojson(route, G):
    coords = [(G.nodes[node]['x'], G.nodes[node]['y']) for node in route]
    return {
        "type": "Feature",
        "geometry": {
            "type": "LineString",
            "coordinates": coords
        },
        "properties": {}
    }
