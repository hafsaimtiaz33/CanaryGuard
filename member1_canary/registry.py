import json
from canary_manager import get_canary_files
from integrity_manager import calculate_hash
def create_registry():
    files = get_canary_files()
    registry = {}
    for file in files:
        registry[file] = calculate_hash(file)
    with open("logs/canary_registry.json", "w") as f:
        json.dump(registry, f, indent=4)
    print("Canary registry created successfully!")
if __name__ == "__main__":
    create_registry()
