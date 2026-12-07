from datetime import datetime
from dotenv import load_dotenv
import json
import os

load_dotenv()
def recallVitals(name) -> dict:
    VITALS_PATH = os.getenv(f"{VITALS_PATH}{name}/{name}.json")
    new_vitals = {}
    tmp_vitals = {}
    if os.path.isdir(VITALS_PATH):
        writeLog(f'Error: Cannot write to "{VITALS_PATH}" as it is a directory')
        return
    if os.path.exists(VITALS_PATH):
        with open(VITALS_PATH, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
