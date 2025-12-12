from apscheduler.schedulers.blocking import BlockingScheduler
from scraper import scrape_top10, save_csv

scheduler = BlockingScheduler()

@scheduler.scheduled_job('interval', minutes=5)
def job():
    df = scrape_top10()
    save_csv(df)
    print("✅ Auto update saved!")

scheduler.start()
