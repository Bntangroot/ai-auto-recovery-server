import os
import json
import pandas as pd


EXPERIMENT_ROOT = "experiments"

OUTPUT_DIR = "dataset"

CSV_FILE = os.path.join(
    OUTPUT_DIR,
    "master_dataset.csv"
)

XLSX_FILE = os.path.join(
    OUTPUT_DIR,
    "master_dataset.xlsx"
)


def build_dataset():

    rows = []

    if not os.path.exists(
        EXPERIMENT_ROOT
    ):

        return False

    for fault in sorted(

        os.listdir(
            EXPERIMENT_ROOT
        )

    ):

        fault_path = os.path.join(

            EXPERIMENT_ROOT,

            fault

        )

        if not os.path.isdir(
            fault_path
        ):
            continue

        for run in sorted(

            os.listdir(
                fault_path
            )

        ):

            summary_file = os.path.join(

                fault_path,

                run,

                "summary.json"

            )

            if not os.path.exists(
                summary_file
            ):
                continue

            try:

                with open(

                    summary_file,

                    "r"

                ) as f:

                    data = json.load(
                        f
                    )

                    rows.append(
                        data
                    )

            except Exception:

                continue

    if not rows:

        return False

    os.makedirs(

        OUTPUT_DIR,

        exist_ok=True

    )

    df = pd.DataFrame(
        rows
    )

    df.to_csv(

        CSV_FILE,

        index=False

    )

    with pd.ExcelWriter(

        XLSX_FILE,

        engine="openpyxl"

    ) as writer:

        df.to_excel(

            writer,

            sheet_name="Summary",

            index=False

        )

    return True
