# InfraSphere – AWS CloudOps Automation & Monitoring Platform

**InfraSphere** is an AWS-based CloudOps automation and infrastructure monitoring project built using AWS, Terraform, Python, Boto3, Linux, CloudWatch, and Amazon S3.

The project demonstrates practical cloud operations skills, including infrastructure provisioning, server health monitoring, automated reporting, backup and recovery, incident troubleshooting, and Python unit testing.

## Project Objectives

- Provision AWS infrastructure using Terraform.
- Configure secure AWS access using IAM.
- Manage an Ubuntu EC2 server.
- Monitor CPU, memory, and disk utilization.
- Configure CloudWatch dashboards and alarms.
- Automate infrastructure health reporting using Python and Boto3.
- Automate project backups to Amazon S3.
- Perform backup versioning and recovery.
- Simulate operational incidents and document recovery procedures.
- Validate Python automation using Pytest.

## Architecture

The architecture diagram and implementation details are available here:

[View InfraSphere Architecture](documentation/architecture.md)

The architecture includes:

- AWS VPC with public and private subnets.
- Ubuntu EC2 instance.
- IAM roles and policies.
- Systems Manager Session Manager.
- CloudWatch Agent, metrics, dashboard, and alarms.
- SNS email notifications.
- S3 backup storage.
- Local Python automation using Boto3 and Windows Task Scheduler.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | Amazon Web Services (AWS) |
| Infrastructure as Code | Terraform |
| Compute | Amazon EC2, Ubuntu 24.04 |
| Networking | VPC, Subnets, Internet Gateway |
| Security | IAM, Security Groups, SSM |
| Monitoring | Amazon CloudWatch, CloudWatch Agent |
| Notifications | Amazon SNS |
| Storage and Backup | Amazon S3 |
| Automation | Python, Boto3, Bash |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Operating System | Windows, Linux |

## Key Features

### 1. AWS Infrastructure Provisioning

- Created an AWS VPC with CIDR `10.20.0.0/16`.
- Configured public and private subnets.
- Configured an Internet Gateway and route tables.
- Provisioned an Ubuntu EC2 instance using Terraform.
- Configured IAM roles and security groups.

### 2. Linux Server Administration

- Managed an Ubuntu 24.04 EC2 server.
- Used AWS Systems Manager Session Manager for remote access.
- Checked server health and resource utilization.
- Managed and recovered the Nginx web service.
- Performed disk and service troubleshooting.

### 3. CloudWatch Monitoring

Configured monitoring for:

- EC2 CPU utilization.
- Server memory utilization.
- Root disk utilization.

Created:

- CloudWatch Agent configuration.
- Custom metrics under the `InfraSphere` namespace.
- CloudWatch dashboard.
- CPU, memory, and disk alarms.

### 4. SNS Notifications

- Created an SNS topic named `InfraSphere-Alerts`.
- Configured an email subscription.
- Connected CloudWatch alarm actions to SNS.
- Verified email delivery using a direct SNS test notification.

### 5. Python and Boto3 Automation

Developed Python scripts for:

- EC2 health checks.
- CloudWatch metric collection.
- Infrastructure health evaluation.
- Automated infrastructure health reports.
- S3 project backups.

Health evaluation supports three statuses:

- `HEALTHY`
- `WARNING`
- `CRITICAL`

### 6. Automated S3 Backup and Recovery

- Created an S3 backup bucket.
- Enabled S3 versioning.
- Configured server-side encryption.
- Enabled S3 Block Public Access.
- Automated project file uploads using Boto3.
- Excluded sensitive and unnecessary files from backups.
- Verified uploaded backup objects.
- Tested restoration of an older object version.
- Configured daily backup execution through Windows Task Scheduler.

### 7. Incident Management and Troubleshooting

Performed controlled troubleshooting exercises involving:

- CPU utilization.
- Memory utilization.
- Disk utilization.
- Nginx service failure and recovery.

Documented the exercises and recovery procedures:

- `documentation/incident-report.md`
- `documentation/nginx-service-recovery-rca.md`
- `documentation/rca-template.md`

### 8. Python Unit Testing

Implemented automated tests using Pytest.

**Latest test result: 40 passed**

Test coverage includes:

- Health evaluation.
- AWS API error handling.
- EC2 health checks.
- CloudWatch metric collection.
- S3 backup functionality.

Run tests from the project root:

```powershell
pytest -v
```

## Project Structure

```text
InfraSphere/
│
├── documentation/
│   ├── architecture.md
│   ├── incident-report.md
│   ├── nginx-service-recovery-rca.md
│   └── rca-template.md
│
├── monitoring/
│   └── dashboard.json
│
├── scripts/
│   ├── cloudwatch_metrics.py
│   ├── ec2_health_check.py
│   ├── health_evaluator.py
│   ├── infrastructure_health_report.py
│   └── s3_backup.py
│
├── terraform/
│   ├── ec2.tf
│   ├── iam.tf
│   ├── internet_gateway.tf
│   ├── main.tf
│   ├── networking.tf
│   ├── output.tf
│   ├── providers.tf
│   ├── route_table.tf
│   ├── security_group.tf
│   └── variables.tf
│
├── tests/
│   ├── test_aws_error_handling.py
│   ├── test_cloudwatch_metrics.py
│   ├── test_ec2_health_check.py
│   ├── test_health_evaluator.py
│   └── test_s3_backup.py
│
├── .gitignore
└── README.md
```

## Running the Python Project

### 1. Clone the repository

```powershell
git clone git clone https://github.com/rajbedase05/InfraSphere.git
cd InfraSphere
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install boto3 pytest
```

### 4. Configure AWS credentials

Configure AWS credentials using the AWS CLI or an appropriate IAM role.

Never commit AWS credentials, secret keys, Terraform state files, or other sensitive information.

### 5. Run the health report

```powershell
python scripts/infrastructure_health_report.py
```

### 6. Run automated tests

```powershell
pytest -v
```

## Skills Demonstrated

- AWS infrastructure provisioning.
- Terraform and Infrastructure as Code.
- Linux server administration.
- AWS IAM and security fundamentals.
- CloudWatch monitoring and alerting.
- Python and Boto3 automation.
- Amazon S3 backup and recovery.
- Incident troubleshooting and RCA documentation.
- Automated testing with Pytest.
- Git and GitHub project management.

## Project Status

**Core implementation completed.**

- AWS infrastructure provisioned.
- Monitoring and notifications configured.
- Python automation scripts implemented.
- Automated S3 backup configured.
- Backup restoration verified.
- Incident exercises documented.
- 40 automated tests passing.

## Project Screenshots

### AWS Monitoring Dashboard
![CloudWatch Dashboard](screenshots/cloudwatch-dashboard.jpeg)

### CloudWatch Alarms
![CloudWatch Alarms](screenshots/cloudwatch-alarms.jpeg)

### EC2 Instance Details
![EC2 Instance Details](screenshots/ec2-instance-details.jpeg)

### IAM Role Permissions
![IAM Role Permissions](screenshots/iam-role-permissions.jpeg)

### S3 Automated Backup
![S3 Backup Objects](screenshots/s3-backup-objects.jpeg)

### Infrastructure Health Report
![Health Report](screenshots/health-report.jpeg)

### Automated Test Results
![Pytest Results](screenshots/pytest-results.jpeg)

## Author

**Rajwardhan Bedase**

Cloud & DevOps | AWS | Linux | Python | Terraform

- GitHub: https://github.com/rajbedase05
- LinkedIn: https://www.linkedin.com/in/rajwardhan-bedase-9204aa28a/

---

*InfraSphere is a hands-on CloudOps learning and portfolio project demonstrating AWS infrastructure operations, monitoring, automation, backup, and troubleshooting.*
