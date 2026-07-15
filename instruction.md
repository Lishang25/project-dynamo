Parse the Apache-style access log file located at `/app/access.log` and summarize its contents into a JSON report.

The task is complete when the following criteria are met:
1. The summary report is written as a valid JSON file to the absolute path `/app/report.json`.
2. The JSON report contains a `total_requests` key showing the total number of request entries in `/app/access.log` (integer).
3. The JSON report contains a `unique_ips` key showing the count of unique client IP addresses (integer).
4. The JSON report contains a `top_path` key showing the most frequently requested path (string).
