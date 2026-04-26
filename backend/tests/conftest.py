import pytest
from app import create_app
from config import Config

class TestConfig(Config):
    TESTING = True
    HAZARD_SCAN_INTERVAL = 10

@pytest.fixture
def app():
    app = create_app(TestConfig)
    return app

@pytest.fixture
def client(app):
    return app.test_client()
