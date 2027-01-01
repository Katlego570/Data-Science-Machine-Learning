import statistics

def generate_sensor_report(readings, safe_min, safe_max):
    if not readings:
        return "No sensor readings available."

    avg_val = statistics.mean(readings)
    min_val = min(readings)
    max_val = max(readings)
    out_of_bounds = [r for r in readings if r < safe_min or r > safe_max]

    report = (
        f"--- Aircraft Sensor Summary ---\n"
        f"Total Samples : {len(readings)}\n"
        f"Average       : {avg_val:.2f}\n"
        f"Min / Max     : {min_val:.2f} / {max_val:.2f}\n"
        f"Alerts        : {len(out_of_bounds)} out-of-range readings\n"
    )
    return report

if __name__ == "__main__":
    sample_temps = [210.5, 215.0, 242.8, 218.3, 255.1]
    print(generate_sensor_report(sample_temps, safe_min=200.0, safe_max=240.0))
