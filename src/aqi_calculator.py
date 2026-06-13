"""
aqi_calculator.py
AQI calculation using PM2.5 breakpoints.
"""

def calculate_aqi(pm25):
    """
    Calculate AQI based on PM2.5 concentration.
    """

    breakpoints = [
        (0.0, 12.0, 0, 50),
        (12.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150),
        (55.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300),
        (250.5, 350.4, 301, 400),
        (350.5, 500.4, 401, 500),
    ]

    for c_low, c_high, i_low, i_high in breakpoints:
        if c_low <= pm25 <= c_high:
            aqi = (
                ((i_high - i_low) / (c_high - c_low))
                * (pm25 - c_low)
            ) + i_low

            return round(aqi)

    return 500