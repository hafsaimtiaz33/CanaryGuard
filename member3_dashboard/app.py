
import os
import json

from flask import (
    Flask, render_template, redirect, url_for,
    request, send_file, abort
)

from database import (
    create_table,
    get_connection,
    get_all_incidents,
    add_incident
)

from report_generator import generate_incident_report

app = Flask(__name__)

# Shared events file in CanaryGuard root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_FILE = os.path.join(BASE_DIR, "shared", "events.json")


def import_detection_events():
    """Import new detection events from shared/events.json."""

    if not os.path.exists(EVENTS_FILE):
        return

    try:
        with open(EVENTS_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)

        if not isinstance(events, list):
            return

        connection = get_connection()
        cursor = connection.cursor()

        for event in events:
            file_name = event.get("file_name", "Unknown file")
            action = event.get("action", "unknown")
            score = int(event.get("threat_score", 0))
            severity = str(event.get("severity", "LOW")).capitalize()

            if severity not in ["Low", "Medium", "High", "Critical"]:
                severity = "Low"

            event_name = f"File {action.title()}: {file_name}"
            description = (
                f"Detection Module reported {action} activity "
                f"on {file_name}. Threat score: {score}."
            )

            # Avoid importing an already existing identical event.
            cursor.execute(
                """
                SELECT id FROM incidents
                WHERE event_name = ?
                AND threat_score = ?
                AND description = ?
                """,
                (event_name, score, description)
            )

            if cursor.fetchone() is None:
                cursor.execute(
                    """
                    INSERT INTO incidents
                    (event_name, severity, threat_score, description)
                    VALUES (?, ?, ?, ?)
                    """,
                    (event_name, severity, score, description)
                )

        connection.commit()
        connection.close()

    except (json.JSONDecodeError, OSError, ValueError, TypeError) as error:
        print("Detection event import error:", error)


# Dashboard
@app.route("/")
def dashboard():

    create_table()
    import_detection_events()

    incidents = get_all_incidents()

    total_incidents = len(incidents)

    high_incidents = sum(
        1 for incident in incidents
        if incident[2].lower() in ["high", "critical"]
    )

    medium_incidents = sum(
        1 for incident in incidents
        if incident[2].lower() == "medium"
    )

    low_incidents = sum(
        1 for incident in incidents
        if incident[2].lower() == "low"
    )

    return render_template(
        "dashboard.html",
        incidents=incidents,
        total_incidents=total_incidents,
        high_incidents=high_incidents,
        medium_incidents=medium_incidents,
        low_incidents=low_incidents
    )


# Incident Details
@app.route("/incident/<int:incident_id>")
def incident_detail(incident_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM incidents WHERE id = ?",
        (incident_id,)
    )

    incident = cursor.fetchone()
    connection.close()

    if incident is None:
        abort(404)

    return render_template(
        "incident.html",
        incident=incident
    )


# Update Incident Status
@app.route("/update-incident/<int:incident_id>", methods=["POST"])
def update_incident(incident_id):

    status = request.form.get("status")

    allowed_statuses = ["Open", "Investigating", "Resolved"]

    if status not in allowed_statuses:
        abort(400)

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE incidents SET status = ? WHERE id = ?",
        (status, incident_id)
    )

    connection.commit()
    connection.close()

    return redirect(
        url_for("incident_detail", incident_id=incident_id)
    )


# Download PDF Report
@app.route("/download-report/<int:incident_id>")
def download_report(incident_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM incidents WHERE id = ?",
        (incident_id,)
    )

    incident = cursor.fetchone()
    connection.close()

    if incident is None:
        abort(404)

    pdf_path = generate_incident_report(incident)

    return send_file(
        pdf_path,
        as_attachment=True
    )


if __name__ == "__main__":

    create_table()

    app.run(debug=True)
