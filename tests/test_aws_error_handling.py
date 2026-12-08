
from unittest.mock import MagicMock, patch

import pytest
from botocore.exceptions import ClientError

from scripts import infrastructure_health_report as report


def make_aws_error():
    return ClientError(
        {
            "Error": {
                "Code": "AccessDenied",
                "Message": "Test permission denied"
            }
        },
        "TestOperation"
    )


@patch.object(report.ec2, "describe_instance_status")
def test_check_ec2_handles_access_denied(mock_describe):
    mock_describe.side_effect = make_aws_error()

    with pytest.raises(ClientError):
        report.check_ec2()


@patch.object(report.cloudwatch, "get_metric_statistics")
def test_get_metric_handles_access_denied(mock_metric):
    mock_metric.side_effect = make_aws_error()

    with pytest.raises(ClientError):
        report.get_metric(
            "CPUUtilization",
            "AWS/EC2",
            [{"Name": "InstanceId", "Value": "i-test"}]
        )


@patch.object(report.ec2, "describe_instance_status")
def test_check_ec2_returns_instance_status(mock_describe):
    mock_describe.return_value = {
        "InstanceStatuses": [
            {
                "InstanceState": {"Name": "running"},
                "SystemStatus": {"Status": "ok"},
                "InstanceStatus": {"Status": "ok"}
            }
        ]
    }

    result = report.check_ec2()

    assert result["InstanceState"]["Name"] == "running"
    assert result["SystemStatus"]["Status"] == "ok"


@patch.object(report.cloudwatch, "get_metric_statistics")
def test_get_metric_returns_none_when_no_datapoints(mock_metric):
    mock_metric.return_value = {"Datapoints": []}

    result = report.get_metric(
        "CPUUtilization",
        "AWS/EC2",
        [{"Name": "InstanceId", "Value": "i-test"}]
    )

    assert result is None
