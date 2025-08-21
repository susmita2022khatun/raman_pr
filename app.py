from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Sentiment Calendar API is running!"}

@app.get("/results")
def get_results():
    df = pd.read_csv("sentiment_results.csv")
    return df.to_dict(orient="records")

@app.get("/calendar", response_class=HTMLResponse)
def get_calendar():
    df = pd.read_csv("sentiment_results.csv")
    grouped = df.groupby("date")["emoji"].apply(lambda x: "".join(x)).reset_index()

    # Build HTML calendar-like table
    html = """
    <html>
    <head>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f6f8;
                text-align: center;
            }
            h1 {
                color: #333;
            }
            table {
                border-collapse: collapse;
                margin: 20px auto;
                width: 80%;
            }
            th, td {
                border: 1px solid #ccc;
                padding: 15px;
                text-align: center;
                font-size: 20px;
            }
            th {
                background-color: #007BFF;
                color: white;
            }
            td {
                background-color: #fff;
            }
            tr:nth-child(even) td {
                background-color: #f9f9f9;
            }
        </style>
    </head>
    <body>
        <h1>📅 Sentiment Calendar</h1>
        <table>
            <tr>
                <th>Date</th>
                <th>Emotions</th>
            </tr>
    """

    for _, row in grouped.iterrows():
        html += f"<tr><td>{row['date']}</td><td>{row['emoji']}</td></tr>"

    html += """
        </table>
    </body>
    </html>
    """

    return HTMLResponse(content=html)
