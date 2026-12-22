import os
import shutil
import subprocess
import time

from ai_agent.schema import create_rollback_result
from monitoring.logger import log_rollback


def rollback_nginx(snapshot_path: str):

    nginx_backup = os.path.join(
        snapshot_path,
        "nginx.conf"
    )

    if not os.path.exists(
        nginx_backup
    ):
        return False

    try:

        shutil.copy2(
            nginx_backup,
            "/etc/nginx/nginx.conf"
        )

        subprocess.run(
            [
                "systemctl",
                "restart",
                "nginx"
            ],
            check=False,
            capture_output=True,
            text=True
        )

        return True

    except:

        return False


def rollback_containers():

    containers = [

        "research-webserver",

        "research-ssh",

        "research-db"

    ]

    restarted = 0

    failed = []

    for container in containers:

        result = subprocess.run(

            [
                "docker",
                "restart",
                container
            ],

            capture_output=True,

            text=True

        )

        if result.returncode == 0:

            restarted += 1

        else:

            failed.append(container)

    return restarted, failed


def rollback(
    experiment,
    snapshot_path
):

    start = time.perf_counter()

    nginx_result = rollback_nginx(
        snapshot_path
    )

    restarted, failed = rollback_containers()

    rollback_time = round(

        time.perf_counter() - start,

        3

    )

    success = (

        nginx_result

        and

        len(failed) == 0

    )

    result = create_rollback_result(

        experiment_id=experiment[
            "experiment_id"
        ],

        rollback_used=True,

        checkpoint=snapshot_path,

        reason="Validation Failed",

        rollback_time=rollback_time

    )

    result["status"] = (

        "SUCCESS"

        if success

        else

        "FAILED"

    )

    result["nginx_restored"] = nginx_result

    result["containers_restarted"] = restarted

    result["failed_containers"] = failed

    log_rollback(

        experiment,

        result

    )

    return result
