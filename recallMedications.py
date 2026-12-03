from config import MEDICATION_PATH 
from datetime import datetime 
import json
import os

def recallMedications() -> dict:
    new_medication = {}
    tmp_medication = {}
    if os.path.isdir(MEDICATION_PATH): 
        return f'Error: Cannot read from "{MEDICATION_PATH}" as it is a directory'
    if os.path.exists(MEDICATION_PATH):
        with open(MEDICATION_PATH, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
