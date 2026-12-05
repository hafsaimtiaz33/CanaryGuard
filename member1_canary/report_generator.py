from integration import get_canary_status
def generate_report():
    status = get_canary_status()
    total = len(status)
    safe = 0
    modified = 0
    missing = 0
    for result in status.values():
        if result == "SAFE":
            safe += 1
        elif result == "MODIFIED":
            modified += 1
        elif result == "FILE MISSING":
            missing += 1
    print("\n===== CANARYGUARD SECURITY REPORT =====")
    print("Total Canary Files:", total)
    print("Safe Files:", safe)
    print("Modified Files:", modified)
    print("Missing Files:", missing)
    print("=======================================")
if __name__ == "__main__":
    generate_report()