import subprocess
import time

from checkpoint.checkpoint import (
    create_checkpoint,
    save_stable_state
)

from ai_agent.rollback_engine import (
    rollback
)

from ai_agent.validator import (
    validate_recovery
)

from ai_agent.memory import (
    remember_fix
)


FAILED_COUNT = 0


def run_command(cmd):

    try:

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )

        return (
            result.returncode
            == 0
        )

    except:
        return False


def restart_service(target):

    service_map = {

        "ssh": [
            "docker",
            "restart",
            "research-ssh"
        ],

        "nginx": [
            "docker",
            "restart",
            "research-webserver"
        ],

        "database": [
            "docker",
            "restart",
            "research-db"
        ]
    }

    cmd = service_map.get(
        target
    )

    if not cmd:
        return False

    return run_command(cmd)


def restart_container(target):

    return restart_service(
        target
    )


def collect_status():

    import socket
    import psutil

    def port_open(port):

        try:

            with socket.create_connection(
                (
                    "localhost",
                    port
                ),
                timeout=2
            ):
                return True

        except:
            return False

    return {

        "cpu":
            psutil.cpu_percent(),

        "ram":
            psutil.virtual_memory().percent,

        "nginx":
            port_open(8080),

        "ssh":
            port_open(2222),

        "db":
            port_open(3306),

        "http":
            port_open(8080),

        "internet":
            True
    }


def execute(
    diagnosis,
    before_status
):

    global FAILED_COUNT

    snapshot = (
        create_checkpoint(
            before_status
        )
    )

    before = before_status

    steps = diagnosis.get(
        "steps",
        []
    )

    anomaly = (
        diagnosis.get(
            "root_cause",
            "unknown"
        )
    )

    for step in steps:

        action = step.get(
            "action"
        )

        target = step.get(
            "target"
        )

        success = False

        if (
            action
            ==
            "restart_service"
        ):

            success = (
                restart_service(
                    target
                )
            )

        elif (
            action
            ==
            "restart_container"
        ):

            success = (
                restart_container(
                    target
                )
            )

        time.sleep(5)

        after = (
            collect_status()
        )

        validation = (
            validate_recovery(
                before,
                after
            )
        )

        if validation.get(
            "recovered"
        ):

            remember_fix(
                anomaly,
                action,
                target,
                True
            )

            save_stable_state(
                snapshot
            )

            FAILED_COUNT = 0

            return (
                "RECOVERY SUCCESS"
            )

        before = after

    FAILED_COUNT += 1

    remember_fix(
        anomaly,
        action,
        target,
        False
    )

    rollback(snapshot)

    if FAILED_COUNT >= 3:

        FAILED_COUNT = 0

        return (
            "ESCALATE_TO_ADMIN"
        )

    return (
        "ROLLBACK EXECUTED"
    )
