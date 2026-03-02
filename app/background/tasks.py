import os
import json
from app.services import nasa_client, flood_detector, road_analyzer, weather_client
from app.utils.geo_utils import bbox_from_tile, deg2num
import logging

logger = logging.getLogger(__name__)

hazard_map = {
    'flood_polygons': [],
    'blocked_edges': []
}

def hazard_scan_task(app):
    with app.app_context():
        logger.info("Starting hazard scan...")
        center_lat, center_lon = 37.7749, -122.4194
        zoom = 9
        x, y = deg2num(center_lat, center_lon, zoom)
        tile_bytes = nasa_client.fetch_satellite_tile(center_lat, center_lon, zoom)
        if tile_bytes is None:
            logger.error("Failed to fetch satellite tile")
            return

        mask = flood_detector.detect_flood_from_image(tile_bytes)
        if mask is None:
            logger.error("Flood detection failed")
            return

        north, south, east, west = bbox_from_tile(x, y, zoom)
        flood_poly = road_analyzer.mask_to_polygon(mask, (west, south, east, north))
        if flood_poly is None:
            logger.info("No flood detected")
            hazard_map['flood_polygons'] = []
            hazard_map['blocked_edges'] = []
            return

        edges = road_analyzer.get_roads_in_bbox(north, south, east, west)
        blocked = road_analyzer.mark_blocked_roads(flood_poly, edges)

        hazard_map['flood_polygons'] = [flood_poly.__geointerface__]
        hazard_map['blocked_edges'] = blocked

        logger.info(f"Hazard scan complete. Blocked edges: {len(blocked)}")

        weather = weather_client.get_weather_forecast(center_lat, center_lon)
        if weather:
            logger.info(f"Weather forecast: {weather['list'][0]['weather'][0]['description']}")
