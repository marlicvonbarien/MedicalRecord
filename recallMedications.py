from datetime import datetime 
from dotenv import load_dotenv
from writeLog import writeLog
import json
import os

load_dotenv()
def recallMedications(name) -> dict:
    MEDICATION_PATH = os.getenv("MEDICATION_PATH") 
    full_path = f"{MEDICATION_PATH}/{name}/medications.json"
    new_medication = {}
    tmp_medication = {}
    if os.path.isdir(full_path): 
        writeLog(f'Error: Cannot read from "{full_path}" as it is a directory')
        return
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
