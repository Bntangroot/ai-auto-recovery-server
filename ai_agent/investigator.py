from ai_agent.tool_executor import (
    docker_ps,
    docker_stats,
    network_ports,
    memory_usage,
    disk_usage,
    process_list,
    container_logs
)


def investigate():

    evidence = {}

    evidence["docker_ps"] = docker_ps().get(
        "stdout",
        ""
    )

    evidence["docker_stats"] = docker_stats().get(
        "stdout",
        ""
    )

    evidence["ports"] = network_ports().get(
        "stdout",
        ""
    )

    evidence["memory"] = memory_usage().get(
        "stdout",
        ""
    )

    evidence["disk"] = disk_usage().get(
        "stdout",
        ""
    )

    evidence["processes"] = process_list().get(
        "stdout",
        ""
    )[:4000]

    evidence["nginx_logs"] = container_logs(
        "research-webserver"
    ).get(
        "stdout",
        ""
    )[:3000]

    evidence["ssh_logs"] = container_logs(
        "research-ssh"
    ).get(
        "stdout",
        ""
    )[:3000]

    evidence["db_logs"] = container_logs(
        "research-db"
    ).get(
        "stdout",
        ""
    )[:3000]

    return evidence
