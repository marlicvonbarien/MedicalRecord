import json 
import os 

from datetime import datetime 
from dotenv import load_dotenv
from writeLog import writeLog

load_dotenv()

def saveNotes(notes: dict,author:str) -> str:
    new_note = {}
    tmp_note = {}
    NOTES_PATH = os.getenv("NOTES_PATH")
    try:
        full_path = f"{NOTES_PATH}/{notes['Patient']}/notes.json"
        if os.path.isdir(full_path):
            writeLog(f'Error: Cannot write to "{full_path}" as it is a directory')
            return
        folder_path = os.path.dirname(full_path)
        os.makedirs(folder_path, exist_ok=True)
        date_time = datetime.now()
        date = date_time.strftime("%Y-%m-%d %H:%M:%S")
        if os.path.exists(full_path): 
            try: 
                with open(full_path, "r", encoding="utf-8") as file:
                    new_note = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open "{full_path}" "{e}"')
                return
            tmp_note[date] = notes
            new_note.update(tmp_note)
            with open(full_path, "w") as f:
                f.write(json.dumps(new_note, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote notes to "{full_path}"')
            return
        else:
            tmp_note[date] = notes
            with open(full_path, "w") as f:
                f.write(json.dumps(tmp_note, indent=4, sort_keys=True))
            writeLog(f'Successfully updated notes "{full_path}"')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
