import pytest
from app.services.nasa_client import fetch_satellite_tile

def test_fetch_tile():
    tile = fetch_satellite_tile(37.7749, -122.4194, zoom=9)
    assert tile is not None
    assert len(tile) > 0
