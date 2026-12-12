import csv
from collections import Counter, defaultdict

file_path = "data/events.csv"

failed_logins = Counter()
successful_logins = []
alerts = []

with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)

    events = list(reader)

for event in events:
    username = event["username"]
    ip = event["source_ip"]
    event_type = event["event_type"]

    if event_type == "LOGIN_FAILED":
        failed_logins[(username, ip)] += 1

    elif event_type == "LOGIN_SUCCESS":
        successful_logins.append(event)

# Detection 1: Repeated failed logins
for (username, ip), count in failed_logins.items():
    if count >= 3:
        alerts.append(
            f"HIGH: {count} failed logins for "
            f"{username} from {ip}"
        )

# Detection 2: Successful login after failed attempts
for event in successful_logins:
    key = (event["username"], event["source_ip"])

    if failed_logins[key] >= 3:
        alerts.append(
            f"HIGH: Successful login after repeated "
            f"failures for {event['username']} "
            f"from {event['source_ip']}"
        )

# Detection 3: Privilege escalation
for event in events:
    if event["event_type"] == "PRIVILEGE_CHANGE":
        alerts.append(
            f"HIGH: Privilege change detected for "
            f"{event['username']} at {event['timestamp']}"
        )

# Detection 4: Unexpected service activity
for event in events:
    if event["event_type"] == "SERVICE_CHANGE":
        alerts.append(
            f"HIGH: Unexpected service activity at "
            f"{event['timestamp']}"
        )

print("\n===== SOC THREAT DETECTION REPORT =====\n")

for alert in alerts:
    print("[ALERT]", alert)

print("\nTotal alerts generated:", len(alerts))

with open("evidence/detection_alerts.txt", "w") as report:
    report.write("SOC AUTOMATED DETECTION REPORT\n\n")
    for alert in alerts:
        report.write(alert + "\n")

    report.write(f"\nTotal alerts: {len(alerts)}\n")

print("\nReport saved to evidence/detection_alerts.txt")
