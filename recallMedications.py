from datetime import datetime 
from dotenv import load_dotenv
from writeLog import writeLog
import json
import os

load_dotenv()
def recallMedications() -> dict:
    MEDICATION_PATH = os.getenv("MEDICATION_PATH")
    new_medication = {}
    tmp_medication = {}
    if os.path.isdir(MEDICATION_PATH): 
        writeLog(f'Error: Cannot read from "{MEDICATION_PATH}" as it is a directory')
        return
    if os.path.exists(MEDICATION_PATH):
        with open(MEDICATION_PATH, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
