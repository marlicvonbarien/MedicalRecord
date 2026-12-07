import json
import os

from datetime import datetime
from dotenv import load_dotenv
from writeLog import writeLog

load_dotenv()
def saveVitals(vitals: dict) -> None:
    new_vitals = {}
    tmp_vitals = {}
    VITALS_PATH = os.getenv("VITALS_PATH")
    try:
        if os.path.isdir(VITALS_PATH):
            writeLog(f'Error: Cannot write to "{VITALS_PATH}" as it is a directory')
            return
        folder_path = os.path.dirname(VITALS_PATH)
        os.makedirs(folder_path, exist_ok=True)
        date_time = datetime.now()
        date = date_time.strftime("%Y-%m-%d %H:%M:%S")
        if os.path.exists(VITALS_PATH):
            try: 
                with open(VITALS_PATH, "r", encoding="utf-8") as file:
                    new_vitals = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open "{VITALS_PATH}" "{e}"')
                return
            tmp_vitals[date] = vitals
            new_vitals.update(tmp_vitals)
            with open(VITALS_PATH, "w") as f:
                f.write(json.dumps(new_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote vitals to "{VITALS_PATH}"')
            return
        else:
            tmp_vitals[date] = vitals
            with open(VITALS_PATH, "w") as f:
                f.write(json.dumps(tmp_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully updated vitals "{VITALS_PATH}"')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
