import os
import hashlib
import json
from activity_logger import log_activity
def get_canary_files():
    folder = "decoy_environment"
    files = []
    if not os.path.exists(folder):
        return files
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        if os.path.isfile(path):
            files.append(path)
    return files
def get_canary_folder():
    return "decoy_environment"
def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()
def check_integrity():
    registry_path = "logs/canary_registry.json"
    if not os.path.exists(registry_path):
        print("Registry not found. Create registry first!")
        return
    with open(registry_path, "r") as file:
        registry = json.load(file)
    for file_path, original_hash in registry.items():
        if not os.path.exists(file_path):
            print("MISSING:", file_path)
            log_activity(file_path, "FILE MISSING")
        else:
            current_hash = calculate_hash(file_path)
            if current_hash == original_hash:
                print("SAFE:", file_path)
                log_activity(file_path, "SAFE")
            else:
                print("MODIFIED:", file_path)
                log_activity(file_path, "MODIFIED")
if __name__ == "__main__":
    check_integrity()
