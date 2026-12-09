import json
import os

from datetime import datetime
from dotenv import load_dotenv
from writeLog import writeLog

load_dotenv()
def saveVitals(vitals: dict,name: str) -> None:
    new_vitals = {}
    tmp_vitals = {}
    VITALS_PATH = os.getenv("VITALS_PATH")
    full_path = f"{VITALS_PATH}/{name}/vitals.json"
    try:
        if os.path.isdir(f"{full_path}"):
            writeLog(f'Error: Cannot write to {full_path} as it is a directory')
            return
        folder_path = os.path.dirname(f"{full_path}")
        os.makedirs(folder_path, exist_ok=True)
        date_time = datetime.now()
        date = date_time.strftime("%Y-%m-%d %H:%M:%S")
        if os.path.exists(f"{full_path}"):
            try: 
                with open(f"{full_path}", "r", encoding="utf-8") as file:
                    new_vitals = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open {full_path} {e}')
                return
            tmp_vitals[date] = vitals
            new_vitals.update(tmp_vitals)
            with open(f"{full_path}", "w") as f:
                f.write(json.dumps(new_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote vitals to {full_path}')
            return
        else:
            tmp_vitals[date] = vitals
            with open(f"{full_path}", "w") as f:
                f.write(json.dumps(tmp_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully updated vitals {full_path}')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
