#sensors.py
# sensors com os dados das tabelas de probabilidade

import random

READINGS_BY_SENSOR = {
    "GPR": ["STRONG", "MODERATE", "WEAK", "NONE"],
    "MAG": ["HIGH", "MEDIUM", "LOW"],
    "VIS": ["SUSPICIOUS", "NORMAL"]
}


def probability_gpr(reading, distance):
    if distance == 0:
        probabilities = {"STRONG": 0.75, "MODERATE": 0.15, "WEAK": 0.07, "NONE": 0.03}
    elif distance == 1:
        probabilities = {"STRONG": 0.10, "MODERATE": 0.70, "WEAK": 0.15, "NONE": 0.05}
    elif distance == 2:
        probabilities = {"STRONG": 0.05, "MODERATE": 0.15, "WEAK": 0.65, "NONE": 0.15}
    else:
        probabilities = {"STRONG": 0.02, "MODERATE": 0.08, "WEAK": 0.15, "NONE": 0.75}
    
    return probabilities[reading]

def probability_mag(reading, distance):
    if distance == 0:
        probabilities = {"HIGH": 0.70, "MEDIUM": 0.20, "LOW": 0.10}
    elif distance == 1:
        probabilities = {"HIGH": 0.15, "MEDIUM": 0.65, "LOW": 0.20}
    else:
        probabilities = {"HIGH": 0.10, "MEDIUM":0.25, "LOW": 0.65}

    return probabilities[reading]

def probability_vis(reading, distance):
    if distance == 0:
        probabilities = {"SUSPICIOUS": 0.60, "NORMAL": 0.40}
    else:
        probabilities = {"SUSPICIOUS": 0.20, "NORMAL": 0.80}

    return probabilities[reading]

def likelihood_sensor(sensor, reading, distance):
    if sensor == "GPR":
        return probability_gpr(reading, distance)
    elif sensor == "MAG":
        return probability_mag(reading, distance)
    elif sensor == "VIS":
        return probability_vis(reading, distance) 
    
def sample_reading(sensor, distance):
    readings = READINGS_BY_SENSOR.get(sensor)
    if readings is None:
        print(f"Sensor desconhecido: {sensor}")

    weights = [likelihood_sensor(sensor, reading, distance) for reading in readings]

    return random.choices(readings, weights=weights, k=1)[0]

