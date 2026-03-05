from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

LABEL_MAP = {
    "LABEL_0": "negative",
    "LABEL_1": "neutral",
    "LABEL_2": "positive"
}

def get_sentiment(text):
    result = sentiment_pipeline(text)[0]
    return {
        "label": LABEL_MAP.get(result["label"], result["label"]),
        "score": round(result["score"], 3)
    }
