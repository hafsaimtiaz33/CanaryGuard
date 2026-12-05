# CanaryGuard – Member 1: Canary & Deception Module
## 1. Introduction
This module creates fake canary files for a controlled decoy environment. These files help the detection module identify suspicious access or modifications.
## 2. Canary Files
The module creates four sample files:
1. financial_records.xlsx
2. employee_credentials.txt
3. customer_data.csv
4. admin_config.json
All data is fictional and created for demonstration purposes.
## 3. Main Components
- **canary_generator.py:** Creates the four canary files.
- **canary_manager.py:** Lists and manages canary file paths.
- **integrity_manager.py:** Calculates SHA-256 hashes and checks file integrity.
- **registry.py:** Stores original file hashes in a JSON registry.
## 4. Integrity Checking
The system compares the current SHA-256 hash of each file with its saved hash.
- SAFE: File content has not changed.
- MODIFIED: File content has changed.
- FILE MISSING: File is no longer present.
## 5. Technologies Used
- Python 3.14
- JSON
- CSV
- OpenPyXL
- SHA-256
## 6. Conclusion
The Canary & Deception Module provides sample decoy files and integrity verification for the CanaryGuard project. It provides a baseline for integration with the detection module.