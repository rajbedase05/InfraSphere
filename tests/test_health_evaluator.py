
from scripts.health_evaluator import evaluate_health


def test_healthy_infrastructure():

    health, problems = evaluate_health(
        "running",
        "ok",
        "ok",
        {
            "CPU": 20,
            "Memory": 30,
            "Disk": 25
        }
    )

    assert health == "HEALTHY"
    assert problems == []


def test_cpu_warning():

    health, problems = evaluate_health(
        "running",
        "ok",
        "ok",
        {
            "CPU": 75,
            "Memory": 30,
            "Disk": 25
        }
    )

    assert health == "WARNING"
    assert "CPU usage is high: 75%" in problems


def test_critical_resource_usage():

    health, problems = evaluate_health(
        "running",
        "ok",
        "ok",
        {
            "CPU": 95,
            "Memory": 30,
            "Disk": 25
        }
    )

    assert health == "CRITICAL"


def test_missing_memory_metric():

    health, problems = evaluate_health(
        "running",
        "ok",
        "ok",
        {
            "CPU": 20,
            "Memory": None,
            "Disk": 25
        }
    )

    assert health == "WARNING"
    assert "Memory metric unavailable" in problems


def test_ec2_instance_not_running():

    health, problems = evaluate_health(
        "stopped",
        "ok",
        "ok",
        {
            "CPU": 20,
            "Memory": 30,
            "Disk": 25
        }
    )

    assert health == "WARNING"
    assert "EC2 instance is not running" in problems
