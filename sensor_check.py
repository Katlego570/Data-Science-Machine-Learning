# Day 3: AeroTwin sensor check

sensors = [
    {"engine": "Left", "temperature": 720, "vibration": 0.4},
    {"engine": "Right", "temperature": 845, "vibration": 0.9},
]

TEMP_LIMIT = 800
VIBRATION_LIMIT = 0.8

for sensor in sensors:
    status = "OK"

    if sensor["temperature"] > TEMP_LIMIT:
        status = "WARNING: Temperature too high"
    elif sensor["vibration"] > VIBRATION_LIMIT:
        status = "WARNING: Vibration too high"

        print(sensor["engine"], "engine:", status)
