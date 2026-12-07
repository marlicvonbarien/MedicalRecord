import os 
import json 
from datetime import datetime 
from dotenv import load_dotenv
from writeLog import writeLog

load_dotenv()

def saveMedications(medications: dict) -> None:
    new_medication = {}
    tmp_medication = {}
    MEDICATION_PATH = os.getenv(f"{MEDICATION_PATH}{name}/medications.json")
    try:
        if os.path.isdir(MEDICATION_PATH):
            writeLog(f'Error: Cannot write to "{MEDICATION_PATH}" as it is a directory')
            return
        folder_path = os.path.dirname(MEDICATION_PATH)
        os.makedirs(folder_path, exist_ok=True)
        date_time = datetime.now()
        date = date_time.strftime("%Y-%m-%d %H:%M:%S")
        if os.path.exists(MEDICATION_PATH): 
            try: 
                with open(MEDICATION_PATH, "r", encoding="utf-8") as file:
                    new_medication = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open "{MEDICATION_PATH}" "{e}"')
                return
            date_list = new_medication.keys()
            for i in date_list:
                medications.update(new_medication[i])
            tmp_medication[date] = medications
            new_medication.update(tmp_medication)
            with open(MEDICATION_PATH, "w") as f:
                f.write(json.dumps(new_medication, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote medications to "{MEDICATION_PATH}"')
            return
        else:
            tmp_medication[date] = medications
            with open(MEDICATION_PATH, "w") as f:
                f.write(json.dumps(tmp_medication, indent=4, sort_keys=True))
            writeLog(f'Successfully updated medications "{MEDICATION_PATH}"')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
