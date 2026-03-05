def decide_action(sentiment, emotion, emotion_confidence):
    risk = "LOW"
    action = "Continue"
    reason = []

    if sentiment == "negative":
        risk = "MEDIUM"
        action = "Respond politely"
        reason.append("Negative sentiment detected")

    if sentiment == "negative" and emotion in ["anger", "fear"]:
        risk = "HIGH"
        action = "Pause posting + PR review"
        reason.append(f"Strong {emotion} emotion detected")

    if emotion_confidence < 0.6 and risk != "LOW":
        risk = "MEDIUM"
        action = "Respond politely"
        reason.append("Low emotion confidence, reducing risk")

    # Numerical risk score (enterprise-style)
    risk_score = 30
    if risk == "MEDIUM":
        risk_score = 60
    elif risk == "HIGH":
        risk_score = 85

    return {
        "recommended_action": action,
        "risk_level": risk,
        "risk_score": risk_score,
        "human_approval_required": True,
        "reasoning": "; ".join(reason)
    }
