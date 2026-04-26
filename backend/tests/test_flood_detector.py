import pytest
import numpy as np
from app.services.flood_detector import detect_flood_from_image
from app.services.nasa_client import fetch_satellite_tile

def test_detection():
    tile = fetch_satellite_tile(37.7749, -122.4194)
    if tile:
        mask = detect_flood_from_image(tile)
        assert mask is not None
        assert isinstance(mask, np.ndarray)
