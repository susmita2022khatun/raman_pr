import pandas as pd
from utils import load_json, save_results
from models import get_sentiment_model
from map import emoji_map, score_map

def process_notes(input_file="input.json"):
    notes_data = load_json(input_file)
    sentiment_model = get_sentiment_model()

    records = []
    for entry in notes_data["notes"]:
        date = entry["date"]
        note = entry["text"]

        result = sentiment_model(note)[0]
        label = result["label"].lower()

        emoji = emoji_map.get(label, "❓")
        score = score_map.get(label, 0)

        records.append({
            "date": pd.to_datetime(date).strftime("%Y-%m-%d"),
            "note": note,
            "label": label,
            "emoji": emoji,
            "score": score
        })

    df = pd.DataFrame(records)
    save_results(df)
    print("Sentiment results saved to sentiment_results.csv")

if __name__ == "__main__":
    process_notes()
