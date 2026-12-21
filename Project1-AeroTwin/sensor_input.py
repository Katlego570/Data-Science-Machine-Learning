def get_sensor_data():
    return {
        "temperature": 25.0,
        "pressure": 101.3,
        "altitude": 0.0,
        "speed": 0.0
    }

if __name__ == "__main__":
    data = get_sensor_data()
    print("AeroTwin sensor data:", data)
