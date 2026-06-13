"""
report_generator.py
Generate alerts summary image.
"""

import os
import pandas as pd
from PIL import Image, ImageDraw


OUTPUT_DIR = "outputs"


def generate_alert_report(csv_file="data/air_quality_logs.csv"):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = pd.read_csv(csv_file)

    alerts = df[df["Alert"] != "No Alert"]

    image = Image.new("RGB", (1000, 600), "white")

    draw = ImageDraw.Draw(image)

    draw.text((40, 20), "ALERTS SUMMARY", fill="black")

    y = 60

    for _, row in alerts.head(15).iterrows():

        line = (
            f"{row['Timestamp']} | "
            f"AQI={row['AQI']} | "
            f"{row['Category']}"
        )

        draw.text((40, y), line, fill="black")

        y += 30

    image.save(f"{OUTPUT_DIR}/alerts_summary.png")

    print("Alerts summary generated.")