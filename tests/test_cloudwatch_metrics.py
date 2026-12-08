
from datetime import datetime, timezone
from unittest.mock import patch

import pytest
from botocore.exceptions import ClientError

from scripts import cloudwatch_metrics as metrics


def make_aws_error():
    return ClientError(
        {
            "Error": {
                "Code": "AccessDenied",
                "Message": "Test permission denied"
            }
        },
        "GetMetricStatistics"
    )


@patch.object(metrics.cloudwatch, "get_metric_statistics")
def test_get_latest_metric_returns_latest_average(mock_metric):

    mock_metric.return_value = {
        "Datapoints": [
            {
                "Timestamp": datetime(2026, 12, 8, 10, 0, tzinfo=timezone.utc),
                "Average": 25.123
            },
            {
                "Timestamp": datetime(2026, 12, 8, 10, 5, tzinfo=timezone.utc),
                "Average": 35.678
            }
        ]
    }

    result = metrics.get_latest_metric(
        "AWS/EC2",
        "CPUUtilization",
        [{"Name": "InstanceId", "Value": "i-test"}]
    )

    assert result == 35.68


@patch.object(metrics.cloudwatch, "get_metric_statistics")
def test_get_latest_metric_returns_none_when_no_datapoints(mock_metric):

    mock_metric.return_value = {
        "Datapoints": []
    }

    result = metrics.get_latest_metric(
        "InfraSphere",
        "mem_used_percent",
        [{"Name": "InstanceId", "Value": "i-test"}]
    )

    assert result is None


@patch.object(metrics.cloudwatch, "get_metric_statistics")
def test_get_latest_metric_handles_aws_access_denied(mock_metric):

    mock_metric.side_effect = make_aws_error()

    with pytest.raises(ClientError):
        metrics.get_latest_metric(
            "AWS/EC2",
            "CPUUtilization",
            [{"Name": "InstanceId", "Value": "i-test"}]
        )


@patch.object(metrics, "get_latest_metric")
def test_main_prints_cloudwatch_report(mock_get_metric, capsys):

    mock_get_metric.side_effect = [12.5, 25.0, 30.5]

    metrics.main()

    output = capsys.readouterr().out

    assert "InfraSphere CloudWatch Report" in output
    assert "CPU Utilization: 12.5%" in output
    assert "Memory Utilization: 25.0%" in output
    assert "Disk Utilization: 30.5%" in output

    assert mock_get_metric.call_count == 3

