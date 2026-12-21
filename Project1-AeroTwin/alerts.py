def check_alerts(sensor_data):
    alerts = []

    if sensor_data["temperature"] > 80:
        alerts.append("Warning: Temperature too high")

    if sensor_data["pressure"] < 80:
        alerts.append("Warning: Pressure too low")

    if sensor_data["speed"] > 250:
        alerts.append("Warning: Speed too high")

    if not alerts:
        alerts.append("All systems normal")

    return alerts
