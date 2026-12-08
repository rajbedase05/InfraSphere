
# InfraSphere – Incident Report & Root Cause Analysis

**Project:** InfraSphere – AWS CloudOps Automation & Monitoring Platform  
**Environment:** AWS EC2 – Ubuntu 24.04  
**Region:** ap-south-1 (Mumbai)  
**Instance ID:** i-07b713fa3383a2b09  
**Date:** 08 December 2026  
**Status:** Testing and recovery verified

---

## 1. Executive Summary

Controlled incident simulations were performed to validate infrastructure monitoring, Linux troubleshooting, and service recovery.

The following areas were tested:

- CPU utilization monitoring
- Memory utilization monitoring
- Disk utilization monitoring
- Nginx web service failure and recovery

CloudWatch successfully collected the tested metrics. The Nginx service was stopped intentionally and successfully restarted.

No CloudWatch alarm threshold was breached during these tests.

---

## 2. CPU Utilization Test

**Objective:** Verify CPU metric collection during a controlled workload.

**Test command:**
```bash
stress --cpu 2 --timeout 30s
```

**Observations:**
- CPU workload executed successfully.
- CloudWatch recorded increased CPU utilization.
- Maximum recorded CPU utilization: approximately 37.30%.
- Alarm threshold: 80%.
- Alarm state: OK.

**Root Cause:** No production incident. CPU load was generated intentionally for testing.

**Recovery:** The stress process completed automatically after 30 seconds.

**Result:** CPU metric collection verified.

---

## 3. Memory Utilization Test

**Objective:** Verify memory metric collection during controlled memory consumption.

**Test command:**
```bash
stress --vm 1 --vm-bytes 150M --timeout 30s
```

**Observations:**
- Memory workload executed successfully.
- CloudWatch recorded memory utilization.
- Maximum recorded memory utilization: approximately 28.25%.
- Alarm threshold: 80%.
- Alarm state: OK.

**Root Cause:** No production incident. Memory consumption was increased intentionally for testing.

**Recovery:** The stress process completed automatically.

**Result:** Memory metric collection verified.

---

## 4. Disk Utilization Test

**Objective:** Verify disk metric collection and disk recovery.

**Test command:**
```bash
sudo fallocate -l 200M /tmp/infrasphere-disk-test.bin
```

**Observations:**
- Temporary 200 MB file created successfully.
- CloudWatch recorded increased disk usage.
- Maximum recorded disk utilization: approximately 25.94%.
- Alarm threshold: 80%.
- Alarm state: OK.

**Cleanup command:**
```bash
sudo rm -f /tmp/infrasphere-disk-test.bin
```

**Recovery verification:**
```bash
df -h /
```

**Final result:**
- Disk utilization: 25%.
- Available space: 8.1 GB.
- Temporary test file removed.

**Root Cause:** No production incident. Disk usage was increased intentionally for testing.

**Result:** Disk monitoring and recovery verified.

---

## 5. Nginx Service Failure and Recovery

**Objective:** Simulate a web service outage and verify recovery.

**Initial verification:**
```bash
systemctl status nginx --no-pager
curl -I http://localhost
```

Initial HTTP response:
```text
HTTP/1.1 200 OK
```

**Failure simulation:**
```bash
sudo systemctl stop nginx
```

**Failure detection:**
```bash
systemctl is-active nginx
```

Observed result:
```text
inactive
```

**Recovery:**
```bash
sudo systemctl start nginx
```

**Post-recovery verification:**
```bash
systemctl status nginx --no-pager
curl -I http://localhost
```

Observed results:
- Nginx: active (running).
- HTTP response: 200 OK.
- Nginx configuration test: SUCCESS.

**Root Cause:** The service was intentionally stopped to simulate an outage. This was not an unexpected production failure.

**Recovery:** Nginx was restarted successfully.

**Result:** Service failure detection and recovery verified.

---

## 6. CloudWatch Alarm Summary

| Alarm | Threshold | Final State |
|---|---:|---|
| InfraSphere-High-CPU | 80% | OK |
| InfraSphere-High-Memory | 80% | OK |
| InfraSphere-High-Disk | 80% | OK |

All three alarms had actions enabled.

**Important:** The tests verified metric collection and recovery. They did not trigger an alarm state transition or verify email delivery from an actual alarm transition.

---

## 7. Preventive and Operational Recommendations

1. Monitor CPU, memory, and disk utilization regularly.
2. Configure CloudWatch alarms with appropriate thresholds.
3. Review CloudWatch dashboards during infrastructure troubleshooting.
4. Check Linux service status using systemctl.
5. Verify application availability using curl.
6. Review service logs when investigating unexpected failures.
7. Maintain automated S3 backups and test recovery periodically.
8. Document incidents and recovery procedures.

---

## 8. Final Conclusion

InfraSphere successfully demonstrated controlled infrastructure monitoring, Linux resource testing, disk cleanup, and Nginx service recovery.

AWS CloudWatch collected the tested metrics, and all three configured alarms remained in OK state.

The project now includes practical examples of CloudOps monitoring and Linux service troubleshooting.

**Overall Result:** Controlled tests completed successfully.
