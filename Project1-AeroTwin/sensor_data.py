def get_sensor_reading():
    return {
        "temperature": 25.0,
        "pressure": 101.3,
        "altitude": 0.0,
        "speed": 0.0
    }

if __name__ == "__main__":
    print(get_sensor_reading())

def check_temperature(temp):
    if temp > 40:
        return "Warning: High temperature"
    return "Temperature normal"

    
def check_pressure(pressure):
    if pressure < 90:
        return "Warning: Low pressure"
    return "Pressure normal"
