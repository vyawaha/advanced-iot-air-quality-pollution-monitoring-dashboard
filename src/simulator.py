"""
simulator.py
Advanced environmental simulation.
"""

import random
from datetime import datetime

pm25_value = 30
mq135_value = 150
temperature_value = 28
humidity_value = 60


def generate_sensor_data():

    global pm25_value
    global mq135_value
    global temperature_value
    global humidity_value

    pm25_value += random.uniform(-8, 8)
    mq135_value += random.randint(-15, 15)

    temperature_value += random.uniform(-0.5, 0.5)
    humidity_value += random.uniform(-2, 2)

    pm25_value = max(5, min(pm25_value, 250))
    mq135_value = max(80, min(mq135_value, 400))

    temperature_value = max(18, min(temperature_value, 40))
    humidity_value = max(30, min(humidity_value, 90))

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mq135": round(mq135_value),
        "pm25": round(pm25_value, 1),
        "temperature": round(temperature_value, 1),
        "humidity": round(humidity_value, 1),
    }