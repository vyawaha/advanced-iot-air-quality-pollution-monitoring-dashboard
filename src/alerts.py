"""
alerts.py
Generate pollution alerts.
"""

def generate_alert(category):

    if category == "Good":
        return "No Alert"

    elif category == "Moderate":
        return "Advisory: Sensitive individuals should limit outdoor activity."

    elif category == "Unhealthy for Sensitive Groups":
        return "Warning: Children and elderly should avoid prolonged exposure."

    elif category == "Unhealthy":
        return "ALERT: Reduce outdoor activities."

    elif category == "Very Unhealthy":
        return "HIGH ALERT: Stay indoors and wear masks."

    else:
        return "EMERGENCY: Hazardous air quality detected!"