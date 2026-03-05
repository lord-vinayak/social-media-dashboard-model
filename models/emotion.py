from transformers import pipeline
emotion_pipeline=pipeline('text-classification',model='j-hartmann/emotion-english-distilroberta-base',return_all_scores=True)
def get_emotion(text):
    emotions = emotion_pipeline(text)[0]
    top_emotion = max(emotions, key=lambda x: x["score"])
    return {
        "emotion": top_emotion["label"],
        "confidence": round(top_emotion["score"], 3)
    }

