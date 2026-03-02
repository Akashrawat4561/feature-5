import pytest
from app.services import routing_engine

def test_route_computation():
    G = routing_engine.load_graph("San Francisco, California")
    route = routing_engine.compute_route(G, 37.7749, -122.4194, 37.3382, -121.8863, [])
    assert route is not None
    assert len(route) > 0
