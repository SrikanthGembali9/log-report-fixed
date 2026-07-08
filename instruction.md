# Access Log Report

Analyze the Apache-style access log located at:

`/app/access.log`

Create a JSON report at:

`/app/report.json`

The JSON file must contain these three fields:

- `total_requests`
- `unique_ips`
- `top_path`

Success criteria:

1. `/app/report.json` exists.
2. `/app/report.json` is valid JSON.
3. `total_requests` equals the number of log entries in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IP addresses in `/app/access.log`.
5. `top_path` equals the most frequently requested URL path in `/app/access.log`.
