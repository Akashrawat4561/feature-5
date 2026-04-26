import cv2
import numpy as np
from skimage import exposure

def detect_flood_from_image(image_bytes):
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if img is None:
        return None

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    return mask

def ndwi_mask(green_band, nir_band):
    green = green_band.astype(float)
    nir = nir_band.astype(float)
    ndwi = (green - nir) / (green + nir + 1e-10)
    return (ndwi > 0).astype(np.uint8) * 255
