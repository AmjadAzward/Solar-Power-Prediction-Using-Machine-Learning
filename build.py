"""Generate historical comparisons from the two plants' 15-minute samples."""
import csv
import json
from collections import defaultdict
from datetime import datetime
from statistics import mean


def plant_data(plant):
    power = defaultdict(list)
    fmt = "%d-%m-%Y %H:%M" if plant == 1 else "%Y-%m-%d %H:%M:%S"
    with open(f"Plant_{plant}_Generation_Data.csv") as file:
        for row in csv.DictReader(file):
            stamp = datetime.strptime(row["DATE_TIME"], fmt)
            power[stamp].append(float(row["AC_POWER"]))

    days = defaultdict(list)
    train = []
    with open(f"Plant_{plant}_Weather_Sensor_Data.csv") as file:
        for row in csv.DictReader(file):
            stamp = datetime.fromisoformat(row["DATE_TIME"])
            if stamp not in power:
                continue
            actual = mean(power[stamp])
            light = float(row["IRRADIATION"])
            if stamp < datetime(2020, 6, 8):
                train.append((light, actual))
            else:
                days[str(stamp.date())].append([stamp.strftime("%H:%M"), round(actual, 1),
                                                light, round(float(row["AMBIENT_TEMPERATURE"]), 1)])
    for samples in days.values():
        for sample in samples:
            neighbors = sorted(train, key=lambda pair: abs(pair[0] - sample[2]))[:15]
            sample[2] = round(mean(y for _, y in neighbors), 1)
    return days


with open("public/data.json", "w") as output:
    json.dump([plant_data(1), plant_data(2)], output, separators=(",", ":"))
