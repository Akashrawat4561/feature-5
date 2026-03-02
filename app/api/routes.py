from flask import Blueprint, request, jsonify
from app.services import routing_engine, road_analyzer
from app.background.tasks import hazard_map
import osmnx as ox

api_bp = Blueprint('api', __name__)

GRAPH = None
try:
    GRAPH = routing_engine.load_graph("San Francisco, California")
except:
    print("Could not load graph. Make sure OSMnx can access the internet.")

@api_bp.route('/route', methods=['POST'])
def get_route():
    data = request.get_json()
    if not data or 'start' not in data or 'end' not in data:
        return jsonify({'error': 'Missing start or end coordinates'}), 400

    start = data['start']
    end = data['end']

    if GRAPH is None:
        return jsonify({'error': 'Graph not loaded'}), 500

    blocked_edges = hazard_map.get('blocked_edges', [])
    route = routing_engine.compute_route(GRAPH, start[0], start[1], end[0], end[1], blocked_edges)
    if route is None:
        return jsonify({'error': 'No route found'}), 404

    geojson = routing_engine.route_to_geojson(route, GRAPH)
    return jsonify({'route': geojson})

@api_bp.route('/hazards', methods=['GET'])
def get_hazards():
    return jsonify({
        'flood_polygons': hazard_map.get('flood_polygons', []),
        'blocked_edges': hazard_map.get('blocked_edges', [])
    })
