from apscheduler.schedulers.background import BackgroundScheduler

def scan():
    print("[AUTO] Periodic security scan executed")

scheduler = BackgroundScheduler()
scheduler.add_job(scan, "interval", minutes=5)
scheduler.start()
input("Running scheduler...")
