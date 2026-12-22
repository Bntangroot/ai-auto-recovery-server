import os
import csv
import json
from datetime import datetime


def _timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def _write_log(
    experiment,
    filename,
    message
):

    path = os.path.join(
        experiment["run_path"],
        filename
    )

    with open(
        path,
        "a"
    ) as f:

        f.write(
            f"[{_timestamp()}] {message}\n"
        )


def log_incident(
    experiment,
    message
):

    _write_log(
        experiment,
        "incident.log",
        message
    )


def log_reasoning(
    experiment,
    diagnosis
):

    path = os.path.join(
        experiment["run_path"],
        "reasoning.json"
    )

    diagnosis["timestamp"] = _timestamp()

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            diagnosis,
            f,
            indent=4
        )


def log_action(
    experiment,
    action,
    target,
    success,
    execution_time
):

    data = {

        "timestamp":
            _timestamp(),

        "action":
            action,

        "target":
            target,

        "success":
            success,

        "execution_time":
            execution_time

    }

    path = os.path.join(
        experiment["run_path"],
        "action.json"
    )

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


def log_validation(
    experiment,
    validation
):

    validation[
        "timestamp"
    ] = _timestamp()

    path = os.path.join(
        experiment["run_path"],
        "validation.json"
    )

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            validation,
            f,
            indent=4
        )


def log_rollback(
    experiment,
    rollback
):

    rollback[
        "timestamp"
    ] = _timestamp()

    path = os.path.join(
        experiment["run_path"],
        "rollback.json"
    )

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            rollback,
            f,
            indent=4
        )


def log_recovery(
    experiment,
    recovery
):

    recovery[
        "timestamp"
    ] = _timestamp()

    path = os.path.join(
        experiment["run_path"],
        "recovery.json"
    )

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            recovery,
            f,
            indent=4
        )


def log_metrics(
    experiment,
    metrics
):

    path = os.path.join(
        experiment["run_path"],
        "metrics.csv"
    )

    file_exists = os.path.exists(
        path
    )

    with open(
        path,
        "a",
        newline=""
    ) as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=metrics.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(
            metrics
        )


def log_summary(
    experiment,
    summary
):

    summary[
        "timestamp"
    ] = _timestamp()

    path = os.path.join(
        experiment["run_path"],
        "summary.json"
    )

    with open(
        path,
        "w"
    ) as f:

        json.dump(
            summary,
            f,
            indent=4
        )
