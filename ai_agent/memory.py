import json
import os


MEMORY_FILE = (
    "logs/ai_memory.json"
)


def init_memory():

    if not os.path.exists(
        MEMORY_FILE
    ):

        with open(
            MEMORY_FILE,
            "w"
        ) as f:

            json.dump(
                {},
                f,
                indent=4
            )


def load_memory():

    init_memory()

    with open(
        MEMORY_FILE,
        "r"
    ) as f:

        return json.load(f)


def save_memory(data):

    with open(
        MEMORY_FILE,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


def remember_fix(
    anomaly,
    action,
    target,
    success
):

    memory = load_memory()

    if anomaly not in memory:

        memory[anomaly] = []

    memory[anomaly].append({

        "action":
            action,

        "target":
            target,

        "success":
            success
    })

    save_memory(memory)


def get_best_strategy(
    anomaly
):

    memory = load_memory()

    if anomaly not in memory:
        return None

    history = memory[
        anomaly
    ]

    score = {}

    for item in history:

        key = (
            item["action"],
            item["target"]
        )

        if key not in score:
            score[key] = 0

        if item["success"]:
            score[key] += 1
        else:
            score[key] -= 1

    if not score:
        return None

    best = max(
        score,
        key=score.get
    )

    return {

        "action":
            best[0],

        "target":
            best[1]
    }
