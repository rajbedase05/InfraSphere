
# InfraSphere – AWS CloudOps Architecture

## 1. Project Overview

InfraSphere is an AWS CloudOps automation and monitoring platform designed to monitor infrastructure health, collect system metrics, detect operational issues, automate backups, and support incident recovery.

## 2. Architecture Diagram

```mermaid
flowchart TB
    USER["CloudOps Engineer"]

    subgraph LOCAL["Local Windows Workstation"]
        PY["Python Automation Scripts<br/>Boto3"]
        TASK["Windows Task Scheduler"]
        TEST["Pytest<br/>40 Tests Passed"]
        TASK --> PY
        PY --- TEST
    end

    subgraph AWS["AWS Cloud – ap-south-1"]
        subgraph VPC["VPC – 10.20.0.0/16"]
            subgraph PUBLIC["Public Subnet – 10.20.1.0/24"]
                EC2["Ubuntu EC2 Instance<br/>InfraSphere Server"]
                AGENT["CloudWatch Agent"]
                NGINX["Nginx Web Service"]
                EC2 --> AGENT
                EC2 --> NGINX
            end

            subgraph PRIVATE["Private Subnet – 10.20.2.0/24"]
                PRIVATE_INFO["Private Network<br/>No EC2 workload deployed"]
            end

            IGW["Internet Gateway"]
            IGW --> PUBLIC
        end

        IAM["IAM Roles and Policies"]
        SSM["AWS Systems Manager<br/>Session Manager"]
        CW["Amazon CloudWatch<br/>CPU, Memory, Disk"]
        DASH["CloudWatch Dashboard"]
        ALARMS["CloudWatch Alarms<br/>CPU, Memory, Disk"]
        SNS["Amazon SNS<br/>Email Notifications"]
        S3["Amazon S3<br/>Encrypted, Versioned Backups"]

        IAM -.-> EC2
        SSM -.-> EC2
        AGENT --> CW
        CW --> DASH
        CW --> ALARMS
        ALARMS --> SNS
    end

    USER --> LOCAL
    USER --> SSM
    PY -->|AWS API via Boto3| AWS
    PY -->|Upload project backups| S3
    SNS --> EMAIL["Email Subscriber"]
```

## 3. Main Components

### Infrastructure
- Amazon VPC
- Public and private subnets
- Internet Gateway
- Ubuntu EC2 instance
- Terraform infrastructure provisioning

### Security and Access
- AWS IAM roles and policies
- AWS Systems Manager Session Manager
- Restricted S3 bucket access
- S3 Block Public Access
- S3 server-side encryption and versioning

### Monitoring
- Amazon CloudWatch
- CloudWatch Agent
- CPU utilization
- Memory utilization
- Disk utilization
- CloudWatch Dashboard
- Three CloudWatch Alarms

### Notifications
- Amazon SNS
- Email subscription
- Alarm notification integration

### Automation
- Python
- Boto3
- EC2 health checks
- CloudWatch metric collection
- Infrastructure health reports
- Automated S3 backups
- Windows Task Scheduler

### Testing and Documentation
- Pytest
- 40 automated tests passing
- Incident report
- Root Cause Analysis (RCA)
- Nginx recovery documentation

## 4. Operational Workflows

### Infrastructure Monitoring
1. EC2 runs Ubuntu.
2. CloudWatch Agent collects memory and disk metrics.
3. EC2 publishes CPU metrics through AWS monitoring.
4. CloudWatch stores and displays metrics.
5. CloudWatch alarms monitor configured thresholds.
6. CloudWatch alarm actions are connected to SNS for email notifications. Direct SNS email delivery was tested successfully.

### Automated Health Reporting
1. Windows Task Scheduler starts the Python health report.
2. Boto3 connects to AWS APIs.
3. The script checks EC2 status and CloudWatch metrics.
4. Health evaluator determines HEALTHY, WARNING, or CRITICAL.
5. The report is written to the local log file.

### Automated Backup
1. Windows Task Scheduler starts the S3 backup script daily.
2. The script collects selected project files.
3. Sensitive files and generated directories are excluded.
4. Boto3 uploads the files to the S3 bucket.
5. S3 stores encrypted, versioned backup objects.

### Incident Recovery
1. Identify the infrastructure issue.
2. Inspect EC2 and CloudWatch status.
3. Investigate the affected service or resource.
4. Apply the recovery action.
5. Verify service health.
6. Record the incident and recovery details.

## 5. Important Implementation Notes

- AWS Region: ap-south-1
- VPC CIDR: 10.20.0.0/16
- EC2 operating system: Ubuntu 24.04
- Monitoring namespace: InfraSphere
- Backup service: Amazon S3
- Automation language: Python
- Infrastructure as Code: Terraform
- Automated test result: 40 passed

The private subnet is provisioned but does not currently host an EC2 workload. The architecture represents the implemented project, not a production deployment with additional services.
