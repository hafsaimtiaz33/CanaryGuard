import json
import os
from datetime import datetime
def log_activity(file_path, status):
    os.makedirs("logs", exist_ok=True)
    log_file = "logs/activity_log.json"
    if os.path.exists(log_file):
        with open(log_file, "r") as file:
            records = json.load(file)
    else:
        records = []
    activity = {
        "file": file_path,
        "status": status,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    records.append(activity)
    with open(log_file, "w") as file:
        json.dump(records, file, indent=4)
    print("Activity logged successfully!")