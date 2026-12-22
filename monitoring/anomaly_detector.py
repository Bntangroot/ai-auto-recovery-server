def classify_anomaly(
    cpu,
    ram,
    latency,
    disk_usage,
    nginx_status,
    internet_status,
    baseline,
    config
):

    anomalies = []
    score = 0
    confidence = 0.5
    root_hypothesis = "NORMAL"

    cpu_threshold = config["cpu_threshold"]
    ram_threshold = config["ram_threshold"]
    latency_threshold = config["latency_threshold"]
    disk_threshold = config["disk_threshold"]

    if not nginx_status:
        anomalies.append("NGINX_DOWN")
        score += 60
        confidence += 0.25
        root_hypothesis = "WEB_SERVER_DOWN"

    if not internet_status:
        anomalies.append("NETWORK_ISSUE")
        score += 40
        confidence += 0.20
        root_hypothesis = "NETWORK_FAILURE"

    if cpu > cpu_threshold:
        anomalies.append("HIGH_CPU")
        score += 20
        confidence += 0.10

    if ram > ram_threshold:
        anomalies.append("HIGH_RAM")
        score += 20
        confidence += 0.10

    if latency > latency_threshold:
        anomalies.append("HIGH_LATENCY")
        score += 15
        confidence += 0.10

    if disk_usage > disk_threshold:
        anomalies.append("DISK_CRITICAL")
        score += 25
        confidence += 0.15

    if baseline:
        cpu_baseline = baseline.get("cpu_avg", cpu)
        ram_baseline = baseline.get("ram_avg", ram)

        if cpu > cpu_baseline * 1.5:
            anomalies.append("CPU_ABNORMAL_SPIKE")
            score += 15

        if ram > ram_baseline * 1.4:
            anomalies.append("RAM_ABNORMAL_SPIKE")
            score += 15

    if score >= config["critical_score"]:
        severity = "CRITICAL"
    elif score >= config["warning_score"]:
        severity = "WARNING"
    else:
        severity = "NORMAL"

    confidence = min(confidence, 0.99)

    return {
        "severity": severity,
        "score": score,
        "confidence": round(confidence, 2),
        "root_hypothesis": root_hypothesis,
        "anomalies": anomalies
    }
