import hashlib
import json
import os
def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as file:
        sha256.update(file.read())
    return sha256.hexdigest()
def check_integrity():
    with open("logs/canary_registry.json", "r") as f:
        registry = json.load(f)
    for file_path, old_hash in registry.items():
        if not os.path.exists(file_path):
            print(file_path, "- FILE MISSING")
            continue
        new_hash = calculate_hash(file_path)
        if old_hash == new_hash:
            print(file_path, "- SAFE")
        else:
            print(file_path, "- MODIFIED")
if __name__ == "__main__":
    check_integrity()
