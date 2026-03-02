import requests
import math
from datetime import datetime
from app.utils.geo_utils import deg2num
import os

NASA_API_KEY = os.environ.get('NASA_API_KEY')

def fetch_satellite_tile(lat, lon, zoom=9, date=None):
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    x, y = deg2num(lat, lon, zoom)
    url = f"https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/MODIS_Terra_CorrectedReflectance_TrueColor/default/{date}/250m/{zoom}/{y}/{x}.jpg"
    headers = {}
    if NASA_API_KEY:
        headers['Authorization'] = f'Bearer {NASA_API_KEY}'
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.content
        else:
            print(f"NASA API error: {response.status_code}")
            return None
    except Exception as e:
        print(f"NASA fetch exception: {e}")
        return None
