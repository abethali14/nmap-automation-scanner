import schedule
import time
from main import execute_scan

schedule.every().day.at("10:00").do(execute_scan)

while True:
    schedule.run_pending()
    time.sleep(60)
