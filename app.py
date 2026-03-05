from fastapi import FastAPI
from models.sentiment import get_sentiment
from models.emotion import get_emotion
from decision_engine.decision_logic import decide_action
from schemas.request_response import CommentRequest, AIResponse
from pr_generator.response_templates import generate_pr_response
from analytics.dashboard import get_dashboard_metrics
from analytics.logger import log_event

app = FastAPI(
    title="Human-First AI PR System",
    description="AI-assisted, human-approved social media intelligence",
    version="1.0"
)

@app.post("/analyze", response_model=AIResponse)
def analyze_comment(request: CommentRequest):
    text = request.text

    sentiment = get_sentiment(text)
    emotion = get_emotion(text)

    decision = decide_action(
        sentiment=sentiment["label"],
        emotion=emotion["emotion"],
        emotion_confidence=emotion["confidence"]
    )

    pr_draft = generate_pr_response(
        risk_level=decision["risk_level"],
        emotion=emotion["emotion"]
    )

    log_event("ANALYSIS", {
        "sentiment": sentiment,
        "emotion": emotion,
        "decision": decision
    })

    return {
        "sentiment": sentiment,
        "emotion": emotion,
        "decision": decision,
        "pr_draft": pr_draft
    }

@app.get("/dashboard")
def dashboard():
    return get_dashboard_metrics()
