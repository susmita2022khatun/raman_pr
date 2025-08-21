import pandas as pd
import torch
from transformers import pipeline

def load_json(file_path: str):
    import json
    with open(file_path, "r") as f:
        return json.load(f)

def save_results(data, file_path="sentiment_results.csv"):
    data.to_csv(file_path, index=False)
