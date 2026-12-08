
import boto3
from datetime import datetime

REGION = "ap-south-1"
INSTANCE_ID = "i-07b713fa3383a2b09"

ec2 = boto3.client("ec2", region_name=REGION)

def check_ec2_status():
    response = ec2.describe_instance_status(
        InstanceIds=[INSTANCE_ID],
        IncludeAllInstances=True
    )

    for instance in response["InstanceStatuses"]:
        print("========== InfraSphere EC2 Health ==========")
        print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Instance ID:", instance["InstanceId"])
        print("Instance State:", instance["InstanceState"]["Name"])
        print("System Status:", instance["SystemStatus"]["Status"])
        print("Instance Status:", instance["InstanceStatus"]["Status"])
        print("============================================")

if __name__ == "__main__":
    check_ec2_status()
