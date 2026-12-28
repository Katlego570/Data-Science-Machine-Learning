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

def check_sensors(altitude, speed, temperature):
    alerts = []

    if altitude > 3000:
        alerts.append("WARNING: Altitude too high")
    if speed > 350:
        alerts.append("WARNING: Speed too high")
    if temperature > 80:
        alerts.append("WARNING: Engine temperature too high")

    if not alerts:
        return "All systems normal"
    return alerts

# Test readings
print(check_sensors(2100, 310, 65))
print(check_sensors(3200, 380, 90))
