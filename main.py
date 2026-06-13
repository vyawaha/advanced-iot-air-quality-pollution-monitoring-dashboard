from src.sensors import VirtualSensors
from src.aqi_calculator import calculate_aqi
from src.classifier import classify_aqi
from src.alerts import generate_alert
from src.logger import initialize_logs, log_data, write_report
import time
from src.visualizer import generate_charts
from src.dashboard import generate_dashboard
from src.report_generator import generate_alert_report

sensor = VirtualSensors()

initialize_logs()

TOTAL_READINGS = 50
for i in range(TOTAL_READINGS):

    data = sensor.read_all()

    aqi = calculate_aqi(data["pm25"])

    category = classify_aqi(aqi)

    alert = generate_alert(category)

    data["aqi"] = aqi
    data["category"] = category
    data["alert"] = alert

    print("\nReading", i + 1)
    print(data)

    log_data(data)
    write_report(data)

    time.sleep(1)
    generate_charts()

    generate_dashboard()

    generate_alert_report()

    print("\nVisualization outputs saved to outputs/")