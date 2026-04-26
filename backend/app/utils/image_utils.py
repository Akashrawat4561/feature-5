import cv2
import numpy as np

def bytes_to_image(image_bytes):
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    return img

def image_to_bytes(img, ext='.jpg'):
    ret, buf = cv2.imencode(ext, img)
    return buf.tobytes()

def save_image(img, path):
    cv2.imwrite(path, img)
