from flask import Flask
from config import DevelopmentConfig, ProductionConfig
from app.background.scheduler import start_scheduler
from flask_cors import CORS
import os

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)
    CORS(app)

    # Register blueprints
    from app.api.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api/v1')

    # Initialize extensions (if any)

    # Start background scheduler (only once)
    if not app.debug or os.environ.get('WERKZEUG_RUN_MAIN') == 'true':
        start_scheduler(app)

    return app
