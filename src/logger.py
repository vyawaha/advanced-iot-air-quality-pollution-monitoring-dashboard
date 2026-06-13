"""
logger.py
CSV and text report generation.
"""

import csv
import os

CSV_FILE = "data/air_quality_logs.csv"
TXT_FILE = "data/air_quality_report.txt"


def initialize_logs():

    os.makedirs("data", exist_ok=True)

    if not os.path.exists(CSV_FILE):

        with open(CSV_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "MQ135",
                "PM2.5",
                "Temperature",
                "Humidity",
                "AQI",
                "Category",
                "Alert"
            ])


def log_data(record):

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            record["timestamp"],
            record["mq135"],
            record["pm25"],
            record["temperature"],
            record["humidity"],
            record["aqi"],
            record["category"],
            record["alert"]
        ])


def write_report(record):

    with open(TXT_FILE, "a") as file:

        file.write(
            f"{record['timestamp']} | "
            f"AQI={record['aqi']} | "
            f"{record['category']} | "
            f"{record['alert']}\n"
        )