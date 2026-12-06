import json
import os
from datetime import datetime
LOG_FILE = "logs/activity_log.json"
def log_activity(file_name, status):
    os.makedirs("logs", exist_ok=True)
    record = {
        "file": file_name,
        "status": status,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as file:
            data = json.load(file)
    else:
        data = []
    data.append(record)
    with open(LOG_FILE, "w") as file:
        json.dump(data, file, indent=4)
    print("Activity logged:", status)
if __name__ == "__main__":
    log_activity("customer_data.csv", "SAFE")
    log_activity("admin_config.json", "MODIFIED")
    log_activity("employee_credentials.txt", "FILE MISSING")
