import os 
import json 
from datetime import datetime 
from dotenv import load_dotenv
from writeLog import writeLog

load_dotenv()

def saveMedications(medications: dict,name) -> None:
    new_medication = {}
    tmp_medication = {}
    MEDICATION_PATH = os.getenv('MEDICATION_PATH') 
    full_path = f"{MEDICATION_PATH}/{name}/medications.json"
    try:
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
                    new_medication = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open "{full_path}" "{e}"')
                return
            date_list = new_medication.keys()
            for i in date_list:
                medications.update(new_medication[i])
            tmp_medication[date] = medications
            new_medication.update(tmp_medication)
            with open(full_path, "w") as f:
                f.write(json.dumps(new_medication, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote medications to "{full_path}"')
            return
        else:
            tmp_medication[date] = medications
            with open(full_path, "w") as f:
                f.write(json.dumps(tmp_medication, indent=4, sort_keys=True))
            writeLog(f'Successfully updated medications "{full_path}"')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
