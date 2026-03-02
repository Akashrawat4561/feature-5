# Real-Time Satellite Hazard Mapping

Identifies floods and blocked regions from satellite imagery and updates rescue routes in real time.

## Setup
1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate it and install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in your API keys.
5. Run: `python run.py`

## API Endpoints
- `POST /api/v1/route` – Get optimal rescue route avoiding current hazards.
- `GET /api/v1/hazards` – Get current hazard map (flood polygons, blocked roads).

## Background Task
The system automatically fetches satellite imagery every 6 hours (configurable) and updates hazard data.
