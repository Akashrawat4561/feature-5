from apscheduler.schedulers.background import BackgroundScheduler
from app.background.tasks import hazard_scan_task
import atexit

scheduler = None

def start_scheduler(app):
    global scheduler
    if scheduler is not None:
        return

    scheduler = BackgroundScheduler()
    interval = app.config.get('HAZARD_SCAN_INTERVAL', 21600)
    scheduler.add_job(func=hazard_scan_task, trigger="interval", seconds=interval, args=[app])
    scheduler.start()
    atexit.register(lambda: scheduler.shutdown())
