
# RCA – Nginx Service Failure and Recovery

## Incident Details

- Incident: Nginx service unavailable
- Environment: AWS EC2 Ubuntu 24.04
- Region: ap-south-1
- Instance: i-07b713fa3383a2b09
- Date: 08 December 2026
- Severity: Low (controlled test)
- Status: Resolved

## 1. Incident Summary

A controlled service outage was simulated by stopping the Nginx service on the InfraSphere EC2 instance.

The service became inactive and was subsequently restarted successfully.

## 2. Impact

- Nginx temporarily stopped responding.
- Local HTTP service availability was interrupted.
- No real customer impact was reported because this was a controlled test.

## 3. Detection

Command:
```bash
systemctl is-active nginx
```

Observed output:
```text
inactive
```

## 4. Root Cause

The Nginx service was intentionally stopped using systemctl to simulate a service failure.

This was a planned test, not an unexpected infrastructure failure.

## 5. Troubleshooting

1. Checked Nginx service status.
2. Verified initial HTTP response using curl.
3. Stopped the Nginx service.
4. Confirmed inactive service state.
5. Started Nginx again.
6. Verified service status and HTTP response.

## 6. Recovery

Command:
```bash
sudo systemctl start nginx
```

Verification:
```bash
systemctl status nginx --no-pager
curl -I http://localhost
```

Results:
- Service: active (running)
- HTTP response: 200 OK
- Nginx configuration test: SUCCESS

## 7. Preventive Actions

- Monitor service availability.
- Configure suitable service health checks.
- Review Nginx logs during unexpected failures.
- Document recovery procedures.
- Consider automated service recovery where appropriate.
- Configure monitoring to detect unexpected Nginx service failures.
- Use CloudWatch alarms or an application-level health check to identify service availability issues.

## 8. Lessons Learned

- systemctl helps manage Linux services.
- curl helps verify HTTP availability.
- A running process and a responding application should both be checked.
- Recovery must be verified after restarting a service.

## 9. Final Result

Nginx service successfully recovered.

**Status: Resolved – Controlled recovery test passed.**
