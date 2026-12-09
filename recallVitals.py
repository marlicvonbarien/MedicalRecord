from datetime import datetime
from dotenv import load_dotenv
from writeLog import writeLog
import json
import os

load_dotenv()
def recallVitals(name) -> dict:
    root = os.getenv("VITALS_PATH")
    main_path = f"{root}/{name}/vitals.json"
    new_vitals = {}
    tmp_vitals = {}
    if os.path.isdir(main_path):
        writeLog(f'Error: Cannot write to "{main_path}" as it is a directory')
        return
    if os.path.exists(main_path):
        with open(main_path, "r", encoding="utf-8") as file:
           return json.load(file)
    else:
        writeLog(f"Error: No such record found in {main_path}")
        return {}
