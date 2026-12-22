import json
import os
from datetime import datetime

BASELINE_FILE = "baseline/baseline.json"


def load_baseline():
    if not os.path.exists(BASELINE_FILE):
        return {}

    try:
        with open(BASELINE_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_baseline(data):
    with open(BASELINE_FILE, "w") as f:
        json.dump(data, f, indent=4)


def update_baseline(cpu, ram, latency):
    baseline = load_baseline()

    hour = str(datetime.now().hour)

    if hour not in baseline:
        baseline[hour] = {
            "cpu_avg": cpu,
            "ram_avg": ram,
            "latency_avg": latency,
            "samples": 1
        }

    else:
        sample = baseline[hour]["samples"]

        baseline[hour]["cpu_avg"] = (
            baseline[hour]["cpu_avg"] * sample + cpu
        ) / (sample + 1)

        baseline[hour]["ram_avg"] = (
            baseline[hour]["ram_avg"] * sample + ram
        ) / (sample + 1)

        baseline[hour]["latency_avg"] = (
            baseline[hour]["latency_avg"] * sample + latency
        ) / (sample + 1)

        baseline[hour]["samples"] += 1

    save_baseline(baseline)


def get_current_baseline():
    baseline = load_baseline()
    hour = str(datetime.now().hour)

    return baseline.get(hour, None)
