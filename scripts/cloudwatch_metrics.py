
import boto3
from datetime import datetime, timedelta, timezone

REGION = "ap-south-1"
INSTANCE_ID = "i-07b713fa3383a2b09"

cloudwatch = boto3.client("cloudwatch", region_name=REGION)


def get_latest_metric(namespace, metric_name, dimensions):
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

    datapoints = response["Datapoints"]

    if not datapoints:
        return None

    latest = max(datapoints, key=lambda point: point["Timestamp"])
    return round(latest["Average"], 2)


def main():
    print("\n========== InfraSphere CloudWatch Report ==========")
    print("Instance ID:", INSTANCE_ID)
    print("Report Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    instance_dimension = [
        {"Name": "InstanceId", "Value": INSTANCE_ID}
    ]

    disk_dimensions = [
        {"Name": "InstanceId", "Value": INSTANCE_ID},
        {"Name": "path", "Value": "/"},
        {"Name": "device", "Value": "nvme0n1p1"},
        {"Name": "fstype", "Value": "ext4"}
    ]

    metrics = [
        ("CPU Utilization", "AWS/EC2", "CPUUtilization", instance_dimension),
        ("Memory Utilization", "InfraSphere", "mem_used_percent", instance_dimension),
        ("Disk Utilization", "InfraSphere", "disk_used_percent", disk_dimensions)
    ]

    for label, namespace, metric_name, dimensions in metrics:
        value = get_latest_metric(namespace, metric_name, dimensions)

        if value is None:
            print(f"{label}: No recent datapoints")
        else:
            print(f"{label}: {value}%")

    print("===================================================\n")


if __name__ == "__main__":
    main()
