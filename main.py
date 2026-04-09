import schedule
import time
import requests

def off_all_terminal():
    for i in range (1,6):
        try:
            requests.get(f"http://10.4.16.22{i}/?text=",timeout=2)
        except:
            continue

def on_all_terminal():
    for i in range (1,6):
        try:
            requests.get(f"http://10.4.16.22{i}/?text=X",timeout=2)
        except:
            continue

def set_roma_gay():
    for i in range(0,7):
        roma_gay = "romagay"
        try:
            requests.get(f"http://10.4.16.22{1}/?text={roma_gay[i]}")
        except:
            continue

schedule.every().day.at("19:45").do(off_all_terminal)
schedule.every().day.at("7:45").do(on_all_terminal)
while True:
    schedule.run_pending()
    time.sleep(1)
