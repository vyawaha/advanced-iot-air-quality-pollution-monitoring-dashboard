"""
visualizer.py
Generate trend charts from CSV logs.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt


OUTPUT_DIR = "outputs"


def generate_charts(csv_file="data/air_quality_logs.csv"):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = pd.read_csv(csv_file)

    readings = range(1, len(df) + 1)

    # AQI Trend
    plt.figure(figsize=(10, 5))
    plt.plot(readings, df["AQI"], marker="o")
    plt.title("AQI Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("AQI")
    plt.grid(True)
    plt.savefig(f"{OUTPUT_DIR}/aqi_trend.png")
    plt.close()

    # Temperature Trend
    plt.figure(figsize=(10, 5))
    plt.plot(readings, df["Temperature"], marker="o")
    plt.title("Temperature Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.savefig(f"{OUTPUT_DIR}/temperature_trend.png")
    plt.close()

    # Humidity Trend
    plt.figure(figsize=(10, 5))
    plt.plot(readings, df["Humidity"], marker="o")
    plt.title("Humidity Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Humidity (%)")
    plt.grid(True)
    plt.savefig(f"{OUTPUT_DIR}/humidity_trend.png")
    plt.close()

    # Pollution Distribution
    plt.figure(figsize=(10, 5))
    df["Category"].value_counts().plot(kind="bar")
    plt.title("Pollution Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.grid(axis="y")
    plt.savefig(f"{OUTPUT_DIR}/pollution_distribution.png")
    plt.close()

    print("Charts generated successfully.")