# Project1-AeroTwin

A digital twin simulation for aircraft sensor monitoring.

## What it does
- Generates and checks sensor data: temperature, pressure, speed, altitude, vibration
- Raises alerts when readings go outside safe limits
- Explores Physics-Informed Neural Networks (PINNs) using the heat equation

## Files
- `sensor_data.py` - sensor readings and basic checks
- `sensor_input.py` - sensor input handling
- `sensor_check.py` - sensor validation
- `sensor_analysis.py` - analysis of sensor data
- `alerts.py` - warning system for unsafe readings
- `src/pinn_model.py` - PINN model with physics loss
- `physics_notes.md` - physics theory notes

## Status
Mid-review version. Core sensor checks and alerts working. PINN training in progress.
