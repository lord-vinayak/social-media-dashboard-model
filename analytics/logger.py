import json
from datetime import datetime

LOG_FILE = "analytics/system_logs.json"

def log_event(event_type, data):
    entry = {
        "timestamp": str(datetime.now()),
        "event_type": event_type,
        "data": data
    }

    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        logs = []

    logs.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)
