"""
dashboard.py
Generate dashboard summary image.
"""

import os
import pandas as pd
from PIL import Image, ImageDraw


OUTPUT_DIR = "outputs"


def generate_dashboard(csv_file="data/air_quality_logs.csv"):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = pd.read_csv(csv_file)

    latest = df.iloc[-1]

    image = Image.new("RGB", (900, 500), "white")

    draw = ImageDraw.Draw(image)

    lines = [
        "AIR QUALITY DASHBOARD SUMMARY",
        "",
        f"Latest AQI: {latest['AQI']}",
        f"Category: {latest['Category']}",
        f"Temperature: {latest['Temperature']} °C",
        f"Humidity: {latest['Humidity']} %",
        f"MQ135: {latest['MQ135']}",
        f"PM2.5: {latest['PM2.5']}",
        f"Alert: {latest['Alert']}",
        "",
        f"Total Readings: {len(df)}"
    ]

    y = 40

    for line in lines:
        draw.text((40, y), line, fill="black")
        y += 40

    image.save(f"{OUTPUT_DIR}/dashboard_summary.png")

    print("Dashboard summary generated.")