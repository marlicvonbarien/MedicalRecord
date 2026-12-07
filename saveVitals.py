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
    try:
        if os.path.isdir(f"{VITALS_PATH}{name}/{name}.json"):
            writeLog(f'Error: Cannot write to "{VITALS_PATH}{name}/{name}.json" as it is a directory')
            return
        folder_path = os.path.dirname(f"{VITALS_PATH}{name}/{name}.json")
        os.makedirs(folder_path, exist_ok=True)
        date_time = datetime.now()
        date = date_time.strftime("%Y-%m-%d %H:%M:%S")
        if os.path.exists(f"{VITALS_PATH}{name}/{name}.json"):
            try: 
                with open(f"{VITALS_PATH}{name}/{name}.json", "r", encoding="utf-8") as file:
                    new_vitals = json.load(file)
            except Exception as e:
                writeLog(f'Unable to open "{VITALS_PATH}{name}/{name}.json "{e}"')
                return
            tmp_vitals[date] = vitals
            new_vitals.update(tmp_vitals)
            with open(f"{VITALS_PATH}{name}/{name}.json", "w") as f:
                f.write(json.dumps(new_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully wrote vitals to "{VITALS_PATH}{name}/{name}.json"')
            return
        else:
            tmp_vitals[date] = vitals
            with open(f"{VITALS_PATH}{name}/{name}.json", "w") as f:
                f.write(json.dumps(tmp_vitals, indent=4, sort_keys=True))
            writeLog(f'Successfully updated vitals "{VITALS_PATH}{name}/{name}.json"')
            return
    except Exception as e:
        writeLog(f"Unable to write to file {e}")
        return
