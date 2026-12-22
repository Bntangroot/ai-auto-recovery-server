import curses
from display import draw, add_log
import psutil
import subprocess
import requests
import socket
import time
import json
import shutil
import sys
import os

from datetime import datetime
from anomaly_detector import classify_anomaly

sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from baseline.baseline_manager import (
    update_baseline,
    get_current_baseline
)
from ai_agent.investigator import (
    investigate
)

CONFIG_FILE = "config/settings.json"
LOG_FILE = "logs/incident.log"


def load_config():

    with open(
        CONFIG_FILE,
        "r"
    ) as f:

        return json.load(f)


def log_incident(message):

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

    add_log(message)


def check_container(name):

    try:

        result = subprocess.run(
            [
                "docker",
                "inspect",
                "-f",
                "{{.State.Running}}",
                name
            ],
            capture_output=True,
            text=True
        )

        return (
            result.stdout
            .strip()
            .lower()
            == "true"
        )

    except:

        return False


def check_nginx():

    return check_container(
        "research-webserver"
    )


def check_ssh():

    return check_container(
        "research-ssh"
    )


def check_database():

    return check_container(
        "research-db"
    )


def check_http():

    try:

        start = time.time()

        response = requests.get(
            "http://localhost:8080",
            timeout=5
        )

        response_time = round(
            (
                time.time()
                - start
            ) * 1000,
            2
        )

        return (
            response.status_code == 200,
            response_time
        )

    except:

        return False, 0


def check_ssh_port():

    try:

        with socket.create_connection(
            (
                "localhost",
                2222
            ),
            timeout=3
        ):

            return True

    except:

        return False


def ping_google():

    try:

        result = subprocess.run(
            [
                "ping",
                "-c",
                "1",
                "8.8.8.8"
            ],
            capture_output=True,
            text=True
        )

        return (
            result.returncode
            == 0
        )

    except:

        return False


def check_latency():

    try:

        result = subprocess.run(
            [
                "ping",
                "-c",
                "1",
                "8.8.8.8"
            ],
            capture_output=True,
            text=True
        )

        output = result.stdout

        if "time=" in output:

            latency = float(
                output
                .split("time=")[1]
                .split()[0]
            )

            return latency

    except:
        pass

    return 0


def check_disk_usage():

    disk = shutil.disk_usage("/")

    return round(
        (
            disk.used
            / disk.total
        ) * 100,
        2
    )


def check_cpu():

    return psutil.cpu_percent(
        interval=1
    )


def check_ram():

    return (
        psutil
        .virtual_memory()
        .percent
    )


def main(stdscr):

    config = load_config()

    interval = config.get(
        "check_interval",
        10
    )

    ai_cooldown = config.get(
        "ai_cooldown",
        60
    )

    last_ai_call = {}

    while True:

        check_start = (
            datetime.now()
        )


        cpu = check_cpu()

        ram = check_ram()

        latency = (
            check_latency()
        )

        disk_usage = (
            check_disk_usage()
        )


        nginx_status = (
            check_nginx()
        )

        ssh_status = (
            check_ssh()
        )

        db_status = (
            check_database()
        )

        (
            http_status,
            response_time
        ) = check_http()

        ssh_port_status = (
            check_ssh_port()
        )

        internet_status = (
            ping_google()
        )


        if not nginx_status:
            log_incident(
                "NGINX DOWN"
            )

        if not ssh_status:
            log_incident(
                "SSH CONTAINER DOWN"
            )

        if not db_status:
            log_incident(
                "DATABASE CONTAINER DOWN"
            )

        if not http_status:
            log_incident(
                "WEB ACCESS FAILED"
            )

        if not ssh_port_status:
            log_incident(
                "SSH PORT 2222 UNREACHABLE"
            )

        if not internet_status:
            log_incident(
                "NETWORK ISSUE DETECTED"
            )


        update_baseline(
            cpu,
            ram,
            latency
        )

        baseline = (
            get_current_baseline()
        )


        anomaly_result = (
            classify_anomaly(
                cpu=cpu,
                ram=ram,
                latency=latency,
                disk_usage=disk_usage,
                nginx_status=nginx_status,
                internet_status=internet_status,
                baseline=baseline,
                config=config
            )
        )


        anomalies = (
            anomaly_result
            .get(
                "anomalies",
                []
            )
        )

        if (
            not ssh_status
            and
            "SSH_DOWN"
            not in anomalies
        ):

            anomalies.append(
                "SSH_DOWN"
            )

            anomaly_result[
                "score"
            ] += 30

        if (
            not db_status
            and
            "DB_DOWN"
            not in anomalies
        ):

            anomalies.append(
                "DB_DOWN"
            )

            anomaly_result[
                "score"
            ] += 40

        if (
            not http_status
            and
            "HTTP_FAILED"
            not in anomalies
        ):

            anomalies.append(
                "HTTP_FAILED"
            )

            anomaly_result[
                "score"
            ] += 20


        score = (
            anomaly_result
            .get(
                "score",
                0
            )
        )

        if score >= config.get(
            "critical_score",
            50
        ):

            anomaly_result[
                "severity"
            ] = "CRITICAL"

        elif score >= config.get(
            "warning_score",
            20
        ):

            anomaly_result[
                "severity"
            ] = "WARNING"

        else:

            anomaly_result[
                "severity"
            ] = "NORMAL"


        status = {
            "cpu": cpu,
            "ram": ram,
            "disk": disk_usage,
            "latency": latency,

            "nginx":
                nginx_status,

            "ssh":
                ssh_status,

            "db":
                db_status,

            "http":
                http_status,

            "ssh_port":
                ssh_port_status,

            "internet":
                internet_status,

            "response_time":
                response_time,

            "severity":
                anomaly_result.get(
                    "severity"
                ),

            "anomalies":
                anomaly_result.get(
                    "anomalies",
                    []
                ),
            "confidence":
            anomaly_result.get(
                "confidence",
                0
            ),

            "root_cause":
                anomaly_result.get(
                    "root_cause",
                    "NORMAL"
                ),

            "reasoning":
                anomaly_result.get(
                    "reasoning",
                    "NORMAL"
                )
            }

        draw(
            stdscr,
            status
        )


        anomaly_key = str(
            sorted(
                anomaly_result.get(
                    "anomalies",
                    []
                )
            )
        )

        now = datetime.now()

        last = (
            last_ai_call
            .get(
                anomaly_key
            )
        )

        cooldown_ok = (
            last is None
            or
            (
                now - last
            ).total_seconds()
            > ai_cooldown
        )

        should_wake_ai = (
            anomaly_result.get(
                "severity"
            )
            in
            [
                "WARNING",
                "CRITICAL"
            ]
        )


        if (
            should_wake_ai
            and
            cooldown_ok
            ):

            last_ai_call[
                anomaly_key
            ] = now

            from ai_agent.diagnose import (
                diagnose
            )

            from ai_agent.action_engine import (
                execute
            )

            log_incident(
                "[AI] analyzing anomaly..."
            )

            try:

                log_incident(
                    "[AI] collecting evidence..."
                )

                evidence = investigate()

                log_incident(
                    "[AI] evidence collected"
                )

                diagnosis = (
                    diagnose(
                        anomaly_result,
                        status,
                        evidence
                    )
                )

                root_cause = diagnosis.get(
                    "root_cause",
                    "unknown"
                )

                confidence = diagnosis.get(
                    "confidence",
                    0
                )

                reasoning = diagnosis.get(
                    "reasoning",
                    "none"
                )

                log_incident(
                    f"[AI] root cause: "
                    f"{root_cause}"
                )

                log_incident(
                    f"[AI] confidence: "
                    f"{confidence}"
                )

                log_incident(
                    f"[AI] reasoning: "
                    f"{reasoning}"
                )

                result = execute(
                    diagnosis,
                    status
                )

                log_incident(
                    f"AI FIX SUCCESS: "
                    f"{result}"
                )

            except Exception as e:

                log_incident(
                    f"AI FIX FAILED: "
                    f"{e}"
                )

        if (
            anomaly_result
            .get(
                "severity"
            )
            != "NORMAL"
        ):

            elapsed = round(
                (
                    datetime.now()
                    - check_start
                ).total_seconds(),
                2
            )

            log_incident(
                f"DETECTION TIME: "
                f"{elapsed}s"
            )

        time.sleep(
            interval
        )


if __name__ == "__main__":
    curses.wrapper(main)
