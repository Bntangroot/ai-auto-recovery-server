from datetime import datetime


def build_reasoning_log(message):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        "logs/reasoning.log",
        "a"
    ) as f:

        f.write(
            f"[{timestamp}] {message}\n"
        )


def reason(anomaly_result, context):

    anomalies = anomaly_result.get(
        "anomalies",
        []
    )

    cpu = context.get("cpu", 0)
    ram = context.get("ram", 0)
    latency = context.get(
        "latency",
        0
    )

    nginx = context.get(
        "nginx",
        False
    )

    ssh = context.get(
        "ssh",
        False
    )

    db = context.get(
        "db",
        False
    )

    http = context.get(
        "http",
        False
    )

    confidence = 0.50

    hypothesis = (
        "UNKNOWN_FAILURE"
    )

    action_plan = []

    target = None


    if (
        "HTTP_FAILED"
        in anomalies
        and nginx
    ):

        hypothesis = (
            "INTERNAL_NGINX_FAILURE"
        )

        confidence = 0.89

        target = "nginx"

        action_plan = [
            "restart_nginx_process",
            "validate_http",
            "restart_container",
            "validate_http",
            "rollback",
            "notify_admin"
        ]

    elif (
        "NGINX_DOWN"
        in anomalies
    ):

        hypothesis = (
            "WEB_CONTAINER_STOPPED"
        )

        confidence = 0.84

        target = "nginx"

        action_plan = [
            "restart_container",
            "validate_http",
            "rollback",
            "notify_admin"
        ]


    elif (
        "SSH_DOWN"
        in anomalies
    ):

        if cpu > 90:

            hypothesis = (
                "SSH_RESOURCE_EXHAUSTION"
            )

            confidence = 0.72

        else:

            hypothesis = (
                "SSH_SERVICE_FAILURE"
            )

            confidence = 0.86

        target = "ssh"

        action_plan = [
            "restart_ssh_service",
            "validate_ssh",
            "restart_container",
            "validate_ssh",
            "rollback",
            "notify_admin"
        ]


    elif (
        "DB_DOWN"
        in anomalies
    ):

        hypothesis = (
            "DATABASE_FAILURE"
        )

        confidence = 0.87

        target = "database"

        action_plan = [
            "restart_database_service",
            "validate_db",
            "restart_container",
            "validate_db",
            "rollback",
            "notify_admin"
        ]


    elif (
        "HIGH_CPU"
        in anomalies
    ):

        hypothesis = (
            "RESOURCE_OVERLOAD"
        )

        confidence = 0.77

        target = "host"

        action_plan = [
            "identify_heavy_process",
            "kill_abnormal_process",
            "validate_cpu",
            "notify_admin"
        ]


    elif (
        "HIGH_RAM"
        in anomalies
    ):

        hypothesis = (
            "POSSIBLE_MEMORY_LEAK"
        )

        confidence = 0.75

        target = "host"

        action_plan = [
            "identify_memory_hog",
            "restart_related_service",
            "validate_ram",
            "notify_admin"
        ]


    elif (
        "NETWORK_ISSUE"
        in anomalies
    ):

        hypothesis = (
            "NETWORK_DEGRADATION"
        )

        confidence = 0.81

        target = "network"

        action_plan = [
            "restart_network",
            "validate_network",
            "notify_admin"
        ]

    result = {
        "hypothesis":
            hypothesis,

        "confidence":
            confidence,

        "target":
            target,

        "recommended_plan":
            action_plan
    }

    build_reasoning_log(
        f"""
Observed: {anomalies}
CPU={cpu}
RAM={ram}
Latency={latency}

Hypothesis:
{hypothesis}

Confidence:
{confidence}

Plan:
{action_plan}
"""
    )

    return result
