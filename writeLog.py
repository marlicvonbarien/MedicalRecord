import os
from datetime import datetime

def writeLog(message: str):
    date_time = datetime.now()
    date = date_time.strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("logs/Systemlog.txt","a",encoding="utf-8") as file:
            file.write(f"{date}: {message}\n")
    except FileNotFoundError:
        print(f"Log file not found")
    except OSError as e:
        print(f"OS error occured {e}")
