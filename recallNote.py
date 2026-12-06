from config import NOTES_PATH 
from datetime import datetime 
import json
import os

def recallNote(patient) -> dict:
    new_note = {}
    tmp_note = {}
    full_path = f"{NOTES_PATH}/{patient}.json" 
    if os.path.isdir(full_path): 
        return f'Error: Cannot read from "{full_path}" as it is a directory'
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
