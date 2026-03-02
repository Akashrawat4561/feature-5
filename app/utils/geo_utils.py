import math

def deg2num(lat_deg, lon_deg, zoom):
    lat_rad = math.radians(lat_deg)
    n = 2.0 ** zoom
    xtile = int((lon_deg + 180.0) / 360.0 * n)
    ytile = int((1.0 - math.asinh(math.tan(lat_rad)) / math.pi) / 2.0 * n)
    return (xtile, ytile)

def num2deg(xtile, ytile, zoom):
    n = 2.0 ** zoom
    lon_deg = xtile / n * 360.0 - 180.0
    lat_rad = math.atan(math.sinh(math.pi * (1 - 2 * ytile / n)))
    lat_deg = math.degrees(lat_rad)
    return (lat_deg, lon_deg)

def bbox_from_tile(xtile, ytile, zoom):
    n = 2.0 ** zoom
    lon_west = xtile / n * 360.0 - 180.0
    lon_east = (xtile + 1) / n * 360.0 - 180.0
    lat_north_rad = math.atan(math.sinh(math.pi * (1 - 2 * ytile / n)))
    lat_south_rad = math.atan(math.sinh(math.pi * (1 - 2 * (ytile + 1) / n)))
    lat_north = math.degrees(lat_north_rad)
    lat_south = math.degrees(lat_south_rad)
    return (lat_north, lat_south, lon_east, lon_west)
