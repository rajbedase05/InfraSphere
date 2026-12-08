
# ==========================================
# InfraSphere - Health Evaluation Module
# ==========================================

CPU_WARNING = 70
MEMORY_WARNING = 80
DISK_WARNING = 80


def evaluate_health(
    instance_state,
    system_status,
    instance_status,
    metrics
):
    """
    Evaluate overall AWS infrastructure health.

    Returns:
        health: HEALTHY, WARNING, or CRITICAL
        problems: List of detected issues
    """

    problems = []

    # Check EC2 instance state

    if instance_state != "running":
        problems.append("EC2 instance is not running")

    # Check AWS system status

    if system_status != "ok":
        problems.append("AWS system status is not OK")

    # Check EC2 instance status

    if instance_status != "ok":
        problems.append("EC2 instance status is not OK")

    # Define metric thresholds

    thresholds = {
        "CPU": CPU_WARNING,
        "Memory": MEMORY_WARNING,
        "Disk": DISK_WARNING
    }

    # Check metrics

    for name, threshold in thresholds.items():

        value = metrics.get(name)

        if value is None:
            problems.append(f"{name} metric unavailable")

        elif value >= threshold:
            problems.append(
                f"{name} usage is high: {value}%"
            )

    # Determine overall health

    if any(
        value is not None and value >= 90
        for value in metrics.values()
    ):
        health = "CRITICAL"

    elif problems:
        health = "WARNING"

    else:
        health = "HEALTHY"

    return health, problems
