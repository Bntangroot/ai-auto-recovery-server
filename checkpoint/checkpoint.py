import os
import json
import shutil
import subprocess

from datetime import datetime


BASE_PATH = "checkpoints"
SNAPSHOT_PATH = os.path.join(
    BASE_PATH,
    "snapshots"
)

STABLE_PATH = os.path.join(
    BASE_PATH,
    "stable"
)

LOG_FILE = "logs/recovery.log"


CONTAINERS = [
    "research-webserver",
    "research-ssh",
    "research-db"
]


def log_checkpoint(message):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        LOG_FILE,
        "a"
    ) as f:

        f.write(
            f"[{timestamp}] "
            f"[CHECKPOINT] "
            f"{message}\n"
        )


def get_container_state():

    result = {}

    for container in CONTAINERS:

        try:

            inspect = subprocess.run(
                [
                    "docker",
                    "inspect",
                    container
                ],
                capture_output=True,
                text=True
            )

            result[
                container
            ] = json.loads(
                inspect.stdout
            )

        except Exception as e:

            result[
                container
            ] = str(e)

    return result


def copy_nginx_config(path):

    source = (
        "/etc/nginx/nginx.conf"
    )

    destination = os.path.join(
        path,
        "nginx.conf"
    )

    if os.path.exists(source):

        shutil.copy2(
            source,
            destination
        )


def create_checkpoint(status=None):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    checkpoint_dir = os.path.join(
        SNAPSHOT_PATH,
        timestamp
    )

    os.makedirs(
        checkpoint_dir,
        exist_ok=True
    )

    docker_state = (
        get_container_state()
    )

    with open(
        os.path.join(
            checkpoint_dir,
            "docker_state.json"
        ),
        "w"
    ) as f:

        json.dump(
            docker_state,
            f,
            indent=4
        )

    if status:

        with open(
            os.path.join(
                checkpoint_dir,
                "metrics.json"
            ),
            "w"
        ) as f:

            json.dump(
                status,
                f,
                indent=4
            )

    try:
        copy_nginx_config(
            checkpoint_dir
        )
    except:
        pass

    log_checkpoint(
        f"Snapshot created: "
        f"{checkpoint_dir}"
    )

    return checkpoint_dir


def save_stable_state(snapshot_path):

    if not os.path.exists(
        snapshot_path
    ):
        return False

    if os.path.exists(
        STABLE_PATH
    ):
        shutil.rmtree(
            STABLE_PATH
        )

    shutil.copytree(
        snapshot_path,
        STABLE_PATH
    )

    log_checkpoint(
        "Stable state updated"
    )

    return True


def get_latest_checkpoint():

    snapshots = sorted(
        os.listdir(
            SNAPSHOT_PATH
        )
    )

    if not snapshots:
        return None

    latest = snapshots[-1]

    return os.path.join(
        SNAPSHOT_PATH,
        latest
    )
