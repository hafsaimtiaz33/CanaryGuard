
import sqlite3
import os

DATABASE = os.path.join(
    os.path.dirname(__file__),
    "incidents.db"
)


def get_connection():
    return sqlite3.connect(DATABASE)


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_name TEXT NOT NULL,
            severity TEXT NOT NULL,
            threat_score INTEGER,
            description TEXT,
            status TEXT DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_incident(event_name, severity, threat_score, description):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incidents
        (event_name, severity, threat_score, description)
        VALUES (?, ?, ?, ?)
    """, (event_name, severity, threat_score, description))

    connection.commit()
    connection.close()


def get_all_incidents():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM incidents ORDER BY id DESC")
    incidents = cursor.fetchall()

    connection.close()
    return incidents

if __name__ == "__main__":
    create_table()
    print("CanaryGuard database created successfully!")
    print("Incidents table is ready.")

if __name__ == "__main__":
    create_table()

    add_incident(
        "Unauthorized File Modification",
        "High",
        90,
        "Important system file was modified without authorization."
    )

    add_incident(
        "Suspicious Login Attempt",
        "Medium",
        65,
        "Multiple unsuccessful login attempts detected."
    )

    add_incident(
        "Unknown File Detected",
        "Low",
        30,
        "An unknown file was detected in the system."
    )

    add_incident(
        "Malicious File Deletion",
        "High",
        95,
        "A suspicious file deletion activity was detected."
    )

    add_incident(
        "Unusual Network Activity",
        "Medium",
        70,
        "Unusual network traffic was detected."
    )

    print("5 sample incidents added successfully!")

