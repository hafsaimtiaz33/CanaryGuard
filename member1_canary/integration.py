from canary_manager import get_canary_files
from integrity_manager import calculate_hash
from activity_logger import log_activity
import json
import os
def get_canary_status():
    with open("logs/canary_registry.json", "r") as f:
        registry = json.load(f)
    results = {}
    for file_path, old_hash in registry.items():
        if not os.path.exists(file_path):
            status = "FILE MISSING"
        elif calculate_hash(file_path) != old_hash:
            status = "MODIFIED"
        else:
            status = "SAFE"
        results[file_path] = status
        log_activity(file_path, status)
    return results
if __name__ == "__main__":
    status = get_canary_status()
    for file_path, result in status.items():
        print(file_path, ":", result)