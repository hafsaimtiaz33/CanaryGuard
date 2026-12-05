import os
import json
import csv
from openpyxl import Workbook
os.makedirs("decoy_environment", exist_ok=True)
# 1. Create Excel financial records
workbook = Workbook()
sheet = workbook.active
sheet.title = "Financial Records"
sheet.append(["Account ID", "Name", "Balance"])
sheet.append(["101", "Demo User", "5000"])
sheet.append(["102", "Test User", "7000"])
workbook.save("decoy_environment/financial_records.xlsx")
# 2. Create employee credentials
with open("decoy_environment/employee_credentials.txt", "w") as f:
    f.write("Username: demo_user\n")
    f.write("Password: fake_password")
# 3. Create customer data
with open("decoy_environment/customer_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Email"])
    writer.writerow(["1", "Demo User", "demo@example.com"])
# 4. Create admin configuration
with open("decoy_environment/admin_config.json", "w") as f:
    json.dump({"system": "CanaryGuard", "type": "decoy"}, f)
print("All canary files created successfully!")
