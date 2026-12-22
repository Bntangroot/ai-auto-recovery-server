import subprocess


def run(cmd):

    try:

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=15
        )

        return {
            "success": True,
            "stdout": result.stdout,
            "stderr": result.stderr
        }

    except Exception as e:

        return {
            "success": False,
            "stdout": "",
            "stderr": str(e)
        }


def docker_ps():

    return run([
        "docker",
        "ps",
        "-a"
    ])


def docker_stats():

    return run([
        "docker",
        "stats",
        "--no-stream"
    ])


def network_ports():

    return run([
        "ss",
        "-tulpn"
    ])


def memory_usage():

    return run([
        "free",
        "-m"
    ])


def disk_usage():

    return run([
        "df",
        "-h"
    ])


def process_list():

    return run([
        "ps",
        "aux"
    ])


def container_logs(container):

    return run([
        "docker",
        "logs",
        "--tail",
        "50",
        container
    ])
