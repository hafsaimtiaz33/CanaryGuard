from canary_manager import get_canary_files
from integrity_manager import calculate_hash
import json
import os
def get_canary_status():
    with open("logs/canary_registry.json", "r") as f:
        registry = json.load(f)
    results = {}
    for file_path, old_hash in registry.items():
        if not os.path.exists(file_path):
            results[file_path] = "FILE MISSING"
        elif calculate_hash(file_path) != old_hash:
            results[file_path] = "MODIFIED"
        else:
            results[file_path] = "SAFE"
    return results
if __name__ == "__main__":
    status = get_canary_status()
    for file_path, result in status.items():
        print(file_path, ":", result)
