import random
from datetime import datetime, timedelta

# Demonstration starting values; these are not actual sensor measurements.
SOURCES = {
    "W001": {"ph": 7.1, "tds": 280, "turbidity": 2.0, "temperature": 26.0},
    "W002": {"ph": 6.4, "tds": 450, "turbidity": 4.5, "temperature": 28.0},
    "W003": {"ph": 8.2, "tds": 520, "turbidity": 6.0, "temperature": 29.0},
}

def generate_reading(source_id):
    """Generate one simulated reading for a water source."""
    if source_id not in SOURCES:
        raise ValueError(f"Unknown source ID: {source_id}")
    base = SOURCES[source_id]
    return {
        "date": datetime.now().isoformat(timespec="seconds"),
        "source_id": source_id,
        "ph": round(max(0, min(14, random.gauss(base["ph"], 0.15))), 2),
        "tds": round(max(0, random.gauss(base["tds"], 15)), 2),
        "turbidity": round(max(0, random.gauss(base["turbidity"], 0.4)), 2),
        "temperature": round(max(-5, min(60, random.gauss(base["temperature"], 0.5))), 2),
    }

def generate_dataset(readings_per_source=10):
    """Generate historical-looking demonstration readings for all sources."""
    readings = []
    now = datetime.now()
    for source_id in SOURCES:
        for i in range(readings_per_source):
            reading = generate_reading(source_id)
            timestamp = now - timedelta(minutes=(readings_per_source - i - 1) * 10)
            reading["date"] = timestamp.isoformat(timespec="seconds")
            readings.append(reading)
    return sorted(readings, key=lambda item: item["date"])
