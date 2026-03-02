import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    NASA_API_KEY = os.environ.get('NASA_API_KEY')
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY')
    DATABASE_URL = os.environ.get('DATABASE_URL')
    # Hazard detection interval in seconds (default 6 hours)
    HAZARD_SCAN_INTERVAL = int(os.environ.get('HAZARD_SCAN_INTERVAL', 21600))

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
