import osmnx as ox
import geopandas as gpd
from shapely.geometry import box, Polygon
import numpy as np

def get_roads_in_bbox(north, south, east, west):
    G = ox.graph_from_bbox(north, south, east, west, network_type='drive')
    nodes, edges = ox.graph_to_gdfs(G)
    return edges

def mask_to_polygon(mask, bounds, threshold_area=100):
    from skimage import measure
    contours = measure.find_contours(mask, 0.5)
    polygons = []
    for contour in contours:
        height, width = mask.shape
        lon_span = bounds[2] - bounds[0]
        lat_span = bounds[3] - bounds[1]
        geo_contour = [(bounds[0] + (col / width) * lon_span,
                        bounds[1] + (row / height) * lat_span) for row, col in contour]
        if len(geo_contour) >= 3:
            poly = Polygon(geo_contour)
            if poly.area > threshold_area:
                polygons.append(poly)
    if polygons:
        return Polygon(polygons[0]) if len(polygons) == 1 else Polygon(polygons).convex_hull
    return None

def mark_blocked_roads(flood_polygon, road_edges):
    if flood_polygon is None:
        return []
    blocked = road_edges[road_edges.intersects(flood_polygon)]
    return blocked.index.tolist()
