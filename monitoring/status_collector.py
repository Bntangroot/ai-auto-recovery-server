import socket
import psutil
import shutil
import subprocess


def is_port_open(host: str, port: int, timeout: int = 2) -> bool:

    try:

        with socket.create_connection(

            (host, port),

            timeout=timeout

        ):

            return True

    except:

        return False


def get_disk_usage() -> float:

    usage = shutil.disk_usage("/")

    return round(

        (usage.used / usage.total) * 100,

        2

    )


def get_network_latency() -> float:

    try:

        result = subprocess.run(

            [
                "ping",
                "-c",
                "1",
                "8.8.8.8"
            ],

            capture_output=True,

            text=True,

            timeout=5

        )

        output = result.stdout

        if "time=" in output:

            latency = output.split(
                "time="
            )[1].split()[0]

            return float(latency)

    except:

        pass

    return -1


def collect_status() -> dict:

    return {

        "cpu":

            psutil.cpu_percent(),

        "ram":

            psutil.virtual_memory().percent,

        "disk":

            get_disk_usage(),

        "latency":

            get_network_latency(),

        "nginx":

            is_port_open(
                "localhost",
                8080
            ),

        "ssh":

            is_port_open(
                "localhost",
                2222
            ),

        "db":

            is_port_open(
                "localhost",
                3306
            ),

        "http":

            is_port_open(
                "localhost",
                8080
            ),

        "internet":

            get_network_latency() != -1

    }
