def get_sensor_reading():
    return {
        "temperature": 25.0,
        "pressure": 101.3,
        "altitude": 0.0,
        "speed": 0.0
    }

def check_temperature(temp):
    if temp > 40:
        return "Warning: High temperature"
    return "Temperature normal"

def check_pressure(pressure):
    if pressure < 90:
        return "Warning: Low pressure"
    return "Pressure normal"

def check_alerts(reading):
    alerts = []
    if reading["temperature"] > 80:
        alerts.append("High temperature")
    if reading["pressure"] < 80:
        alerts.append("Low pressure")
    return alerts

if __name__ == "__main__":
    reading = get_sensor_reading()
    print(reading)
    print(check_temperature(reading["temperature"]))
    print(check_pressure(reading["pressure"]))
    print("Alerts:", check_alerts(reading))
