from config import VITALS_PATH
from datetime import datetime
import json
import os

def recallVitals() -> dict:
    new_vitals = {}
    tmp_vitals = {}
    if os.path.isdir(VITALS_PATH):
        return f'Error: Cannot write to "{VITALS_PATH}" as it is a directory'
    if os.path.exists(VITALS_PATH):
        with open(VITALS_PATH, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
