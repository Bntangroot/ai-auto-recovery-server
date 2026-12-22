import os
import json
from datetime import datetime


EXPERIMENT_ROOT = "experiments"


def _next_run_number(folder):
    """
    Cari nomor run berikutnya.
    """

    if not os.path.exists(folder):
        return 1

    runs = []

    for item in os.listdir(folder):

        if item.startswith("run_"):

            try:
                runs.append(
                    int(
                        item.replace(
                            "run_",
                            ""
                        )
                    )
                )

            except:
                pass

    if not runs:
        return 1

    return max(runs) + 1


def start_experiment(
    fault_type="unknown"
):
    """
    Membuat folder eksperimen baru.

    Return:
    {
        experiment_id,
        run_number,
        fault_type,
        run_path
    }
    """

    fault_folder = os.path.join(
        EXPERIMENT_ROOT,
        fault_type
    )

    os.makedirs(
        fault_folder,
        exist_ok=True
    )

    run_number = _next_run_number(
        fault_folder
    )

    run_name = (
        f"run_{run_number:03d}"
    )

    run_path = os.path.join(
        fault_folder,
        run_name
    )

    os.makedirs(
        run_path,
        exist_ok=True
    )

    experiment_id = (
        f"{fault_type}_{run_number:03d}"
    )

    metadata = {

        "experiment_id":
            experiment_id,

        "fault_type":
            fault_type,

        "run_number":
            run_number,

        "created_at":
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

    }

    with open(

        os.path.join(
            run_path,
            "metadata.json"
        ),

        "w"

    ) as f:

        json.dump(

            metadata,

            f,

            indent=4

        )

    return {

        "experiment_id":
            experiment_id,

        "fault_type":
            fault_type,

        "run_number":
            run_number,

        "run_path":
            run_path

    }


def save_summary(
    experiment,
    summary
):
    """
    Menyimpan summary.json
    """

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


def save_json(
    experiment,
    filename,
    data
):
    """
    Simpan file json bebas.
    """

    path = os.path.join(

        experiment["run_path"],

        filename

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


def append_log(
    experiment,
    filename,
    message
):
    """
    Append log ke folder eksperimen.
    """

    path = os.path.join(

        experiment["run_path"],

        filename

    )

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        path,
        "a"
    ) as f:

        f.write(
            f"[{timestamp}] {message}\n"
        )
