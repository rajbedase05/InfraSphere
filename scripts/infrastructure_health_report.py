
import boto3
import logging
import os

from datetime import datetime, timedelta, timezone
from botocore.exceptions import ClientError, BotoCoreError

# Support both direct execution and pytest package imports
try:
    from .health_evaluator import evaluate_health
except ImportError:
    from health_evaluator import evaluate_health


# ==========================================
# CONFIGURATION
# ==========================================

REGION = "ap-south-1"
INSTANCE_ID = "i-07b713fa3383a2b09"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "infrasphere-health.log")

os.makedirs(LOG_DIR, exist_ok=True)


# ==========================================
# LOGGING CONFIGURATION
# ==========================================

logger = logging.getLogger("InfraSphere")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(LOG_FILE)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


# ==========================================
# AWS CLIENTS
# ==========================================

ec2 = boto3.client("ec2", region_name=REGION)
cloudwatch = boto3.client("cloudwatch", region_name=REGION)


# ==========================================
# EC2 HEALTH CHECK
# ==========================================

def check_ec2():

    try:
        response = ec2.describe_instance_status(
            InstanceIds=[INSTANCE_ID],
            IncludeAllInstances=True
        )

        statuses = response.get("InstanceStatuses", [])

        if not statuses:
            logger.warning("No EC2 instance status information found")
            return None

        return statuses[0]

    except (ClientError, BotoCoreError):
        logger.exception("EC2 health check failed")
        raise


# ==========================================
# CLOUDWATCH METRIC COLLECTION
# ==========================================

def get_metric(metric_name, namespace, dimensions):

    try:
        end_time = datetime.now(timezone.utc)
        start_time = end_time - timedelta(minutes=15)

        response = cloudwatch.get_metric_statistics(
            Namespace=namespace,
            MetricName=metric_name,
            Dimensions=dimensions,
            StartTime=start_time,
            EndTime=end_time,
            Period=300,
            Statistics=["Average"]
        )

        datapoints = response.get("Datapoints", [])

        if not datapoints:
            logger.warning(
                "%s metric unavailable: no CloudWatch datapoints",
                metric_name
            )
            return None

        latest_datapoint = max(
            datapoints,
            key=lambda datapoint: datapoint["Timestamp"]
        )

        return round(latest_datapoint["Average"], 2)

    except (ClientError, BotoCoreError):
        logger.exception(
            "CloudWatch metric collection failed: %s",
            metric_name
        )
        raise


# ==========================================
# MAIN HEALTH REPORT
# ==========================================

def main():

    print("\n========== InfraSphere Health Report ==========")

    generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"Generated: {generated_time}")
    print(f"Instance: {INSTANCE_ID}")
    print(f"Region: {REGION}")

    # --------------------------------------
    # EC2 HEALTH
    # --------------------------------------

    print("\n--- EC2 Health ---")

    ec2_status = check_ec2()

    if ec2_status is None:
        print("EC2 status information unavailable")
        print("\nOverall Infrastructure Status: CRITICAL")

        logger.error(
            "Instance=%s | Status=CRITICAL | EC2 status unavailable",
            INSTANCE_ID
        )
        return

    instance_state = ec2_status["InstanceState"]["Name"]
    system_status = ec2_status["SystemStatus"]["Status"]
    instance_status = ec2_status["InstanceStatus"]["Status"]

    print(f"Instance State: {instance_state}")
    print(f"System Status: {system_status}")
    print(f"Instance Status: {instance_status}")

    # --------------------------------------
    # CLOUDWATCH DIMENSIONS
    # --------------------------------------

    instance_dimensions = [
        {
            "Name": "InstanceId",
            "Value": INSTANCE_ID
        }
    ]

    disk_dimensions = [
        {
            "Name": "InstanceId",
            "Value": INSTANCE_ID
        },
        {
            "Name": "path",
            "Value": "/"
        },
        {
            "Name": "device",
            "Value": "nvme0n1p1"
        },
        {
            "Name": "fstype",
            "Value": "ext4"
        }
    ]

    # --------------------------------------
    # RESOURCE METRICS
    # --------------------------------------

    print("\n--- Resource Utilization ---")

    cpu = get_metric(
        "CPUUtilization",
        "AWS/EC2",
        instance_dimensions
    )

    memory = get_metric(
        "mem_used_percent",
        "InfraSphere",
        instance_dimensions
    )

    disk = get_metric(
        "disk_used_percent",
        "InfraSphere",
        disk_dimensions
    )

    print(f"CPU: {cpu}%")
    print(f"Memory: {memory}%")
    print(f"Disk: {disk}%")

    metrics = {
        "CPU": cpu,
        "Memory": memory,
        "Disk": disk
    }

    # --------------------------------------
    # INFRASTRUCTURE HEALTH EVALUATION
    # --------------------------------------

    health, problems = evaluate_health(
        instance_state,
        system_status,
        instance_status,
        metrics
    )

    print("\n--- Overall Infrastructure Status ---")
    print(f"Status: {health}")

    if problems:
        print("\nDetected Issues:")

        for problem in problems:
            print(f"- {problem}")

    else:
        print("No infrastructure issues detected.")

    print("===============================================\n")

    # --------------------------------------
    # LOG REPORT
    # --------------------------------------

    issue_text = "; ".join(problems) if problems else "None"

    logger.info(
        "Instance=%s | Status=%s | EC2_State=%s | "
        "System=%s | Instance_Check=%s | "
        "CPU=%s | Memory=%s | Disk=%s | Issues=%s",
        INSTANCE_ID,
        health,
        instance_state,
        system_status,
        instance_status,
        cpu,
        memory,
        disk,
        issue_text
    )

    print(f"Log saved: {LOG_FILE}")


# ==========================================
# SCRIPT ENTRY POINT
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:
        logger.exception("Health report execution failed")

        print("\nERROR: Infrastructure health report failed.")
        print(f"Details: {error}")
