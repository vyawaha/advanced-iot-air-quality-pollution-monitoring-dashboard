"""
sensors.py
Sensor abstraction layer for virtual simulation.
"""
from .simulator import generate_sensor_data

class VirtualSensors:
    def read_all(self):
        return generate_sensor_data()
