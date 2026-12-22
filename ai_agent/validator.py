import os
import shutil
import subprocess

from datetime import datetime


LOG_FILE = "logs/rollback.log"


def log_rollback(message):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        LOG_FILE,
        "a"
    ) as f:

        f.write(
            f"[{timestamp}] "
            f"{message}\n"
        )


def rollback_nginx(snapshot_path):

    nginx_backup = os.path.join(
        snapshot_path,
        "nginx.conf"
    )

    if os.path.exists(
        nginx_backup
    ):

        shutil.copy2(
            nginx_backup,
            "/etc/nginx/nginx.conf"
        )

        subprocess.run(
            [
                "systemctl",
                "restart",
                "nginx"
            ]
        )

        log_rollback(
            "Nginx restored"
        )


def rollback_containers():

    containers = [
        "research-webserver",
        "research-ssh",
        "research-db"
    ]

    for container in containers:

        subprocess.run(
            [
                "docker",
                "restart",
                container
            ]
        )

    log_rollback(
        "Containers restarted"
    )


def rollback(snapshot_path):

    log_rollback(
        f"Rollback started: "
        f"{snapshot_path}"
    )

    try:

        rollback_nginx(
            snapshot_path
        )

    except Exception as e:

        log_rollback(
            f"Nginx restore failed: "
            f"{e}"
        )

    try:

        rollback_containers()

    except Exception as e:

        log_rollback(
            f"Container rollback failed: "
            f"{e}"
        )

    log_rollback(
        "Rollback completed"
    )

    return True
