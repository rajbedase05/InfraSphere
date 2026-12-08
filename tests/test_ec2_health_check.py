
from unittest.mock import patch

import pytest
from botocore.exceptions import ClientError

from scripts import ec2_health_check as health


def make_aws_error():
    return ClientError(
        {
            "Error": {
                "Code": "AccessDenied",
                "Message": "Test permission denied"
            }
        },
        "DescribeInstanceStatus"
    )


@patch.object(health.ec2, "describe_instance_status")
def test_ec2_running(mock_describe, capsys):

    mock_describe.return_value = {
        "InstanceStatuses": [
            {
                "InstanceId": "i-test123",
                "InstanceState": {"Name": "running"},
                "SystemStatus": {"Status": "ok"},
                "InstanceStatus": {"Status": "ok"}
            }
        ]
    }

    health.check_ec2_status()

    output = capsys.readouterr().out

    assert "Instance State: running" in output
    assert "System Status: ok" in output
    assert "Instance Status: ok" in output


@patch.object(health.ec2, "describe_instance_status")
def test_ec2_stopped(mock_describe, capsys):

    mock_describe.return_value = {
        "InstanceStatuses": [
            {
                "InstanceId": "i-test123",
                "InstanceState": {"Name": "stopped"},
                "SystemStatus": {"Status": "not-applicable"},
                "InstanceStatus": {"Status": "not-applicable"}
            }
        ]
    }

    health.check_ec2_status()

    output = capsys.readouterr().out

    assert "Instance State: stopped" in output
    assert "System Status: not-applicable" in output


@patch.object(health.ec2, "describe_instance_status")
def test_ec2_api_access_denied(mock_describe):

    mock_describe.side_effect = make_aws_error()

    with pytest.raises(ClientError):
        health.check_ec2_status()


@patch.object(health.ec2, "describe_instance_status")
def test_ec2_no_instance_status(mock_describe, capsys):

    mock_describe.return_value = {
        "InstanceStatuses": []
    }

    health.check_ec2_status()

    output = capsys.readouterr().out

    assert output == ""

