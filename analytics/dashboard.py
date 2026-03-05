import json
from collections import Counter

LOG_FILE = "analytics/system_logs.json"

def get_dashboard_metrics():
    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        return {}

    risks = []
    emotions = []
    approvals = []

    for log in logs:
        if log["event_type"] == "ANALYSIS":
            decision = log["data"].get("decision", {})
            emotion = log["data"].get("emotion", {})
            if "risk_level" in decision:
                risks.append(decision["risk_level"])
            if "emotion" in emotion:
                emotions.append(emotion["emotion"])

        if log["event_type"] == "HUMAN_APPROVAL":
            approvals.append(log["data"].get("approved"))

    return {
        "total_comments": len(risks),
        "risk_distribution": dict(Counter(risks)),
        "emotion_distribution": dict(Counter(emotions)),
        "human_approvals": approvals.count(True),
        "human_rejections": approvals.count(False)
    }
