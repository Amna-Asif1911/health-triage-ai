from datetime import datetime, timedelta

from utils.database import fetch_reports


# =========================
# DETECT CLUSTERS
# =========================

def detect_outbreak_clusters():

    reports = fetch_reports()

    clusters = {}

    current_time = datetime.now()

    for report in reports:

        severity = report[3]

        location = report[6]

        timestamp = report[7]

        # Skip unknown locations
        if location == "Unknown":

            continue

        # Convert timestamp string to datetime
        report_time = datetime.strptime(
            timestamp,
            "%Y-%m-%d %H:%M:%S"
        )

        # Check if within last 72 hours
        if current_time - report_time <= timedelta(hours=72):

            # Only severe cases
            if severity >= 3:

                if location not in clusters:

                    clusters[location] = 0

                clusters[location] += 1

    # Final outbreak alerts
    outbreak_alerts = []

    for location, count in clusters.items():

        if count >= 3:

            outbreak_alerts.append({

                "location": location,

                "count": count

            })

    return outbreak_alerts