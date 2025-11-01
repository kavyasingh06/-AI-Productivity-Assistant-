from apscheduler.schedulers.background import BackgroundScheduler

def daily_task_reminder():
    print("Reminder: Check emails and plan your tasks today!")

scheduler = BackgroundScheduler()
scheduler.add_job(daily_task_reminder, 'cron', hour=9)
scheduler.start()
