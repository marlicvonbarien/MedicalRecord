from datetime import datetime 
from dotenv import load_dotenv
import json
import os

load_dotenv()
def recallNote(patient) -> dict:
    NOTES_PATH = os.getenv("NOTES_PATH")
    new_note = {}
    tmp_note = {}
    full_path = f"{NOTES_PATH}/{patient}/notes.json" 
    if os.path.isdir(full_path): 
        return f'Error: Cannot read from "{full_path}" as it is a directory'
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as file:
           return json.load(file)
    return {}
