from app import app, scheduler 

if __name__ == "__main__":
    with app.app_context():
        app.logger.info("Cron worker starting")
        scheduler.start()
        scheduler._event.wait()
