def calculate_health_score(status):

    score = 100

    cpu = status.get(
        "cpu",
        0
    )

    ram = status.get(
        "ram",
        0
    )

    latency = status.get(
        "latency",
        0
    )

    nginx = status.get(
        "nginx",
        True
    )

    ssh = status.get(
        "ssh",
        True
    )

    db = status.get(
        "db",
        True
    )

    http = status.get(
        "http",
        True
    )

    internet = status.get(
        "internet",
        True
    )


    if cpu > 70:
        score -= 15

    if cpu > 90:
        score -= 25

    if ram > 80:
        score -= 15

    if ram > 95:
        score -= 25

    if latency > 100:
        score -= 10

    if latency > 300:
        score -= 20


    if not nginx:
        score -= 25

    if not ssh:
        score -= 25

    if not db:
        score -= 25

    if not http:
        score -= 20

    if not internet:
        score -= 30

    return max(
        score,
        0
    )
