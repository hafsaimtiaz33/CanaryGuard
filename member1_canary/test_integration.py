from integration import get_canary_status
status = get_canary_status()
print("Canary Integration Test")
for file, result in status.items():
    print(file, ":", result)