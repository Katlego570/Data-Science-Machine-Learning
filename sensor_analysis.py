import pandas as pd

# Sample flight sensor data
data = {
    "time": [1, 2, 3, 4, 5],
    "altitude": [1000, 1500, 2000, 1950, 2100],
    "speed": [250, 280, 300, 295, 310],
    "temperature": [15, 10, 5, 6, 4]
}

df = pd.DataFrame(data)

print(df.describe())
print("\nAverage speed:", df["speed"].mean())
print("Max altitude:", df["altitude"].max())

# Flag abnormal readings
abnormal = df[df["temperature"] < 5]
print("\nLow temperature readings:")
print(abnormal)
