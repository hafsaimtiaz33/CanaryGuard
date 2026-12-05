from detection_engine import analyze_event
import json

action = input("Enter action (modified / renamed / deleted): ")

score, severity = analyze_event(action)

event = {
    "file_name": "financial_records.xlsx",
    "action": action,
    "threat_score": score,
    "severity": severity
}

with open("shared/events.json", "w") as file:
    json.dump([event], file, indent=4)

print("\nALERT GENERATED")
print("Threat Score:", score)
print("Severity:", severity)

from detection_engine import analyze_multiple_files

score, severity = analyze_multiple_files()

print("\nMULTIPLE FILE ATTACK DETECTED")
print("Threat Score:", score)
print("Severity:", severity)