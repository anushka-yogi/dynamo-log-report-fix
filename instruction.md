There is an Apache-style access log at /app/access.log. Parse it and write a JSON report to /app/report.json.

The report must be a JSON object with exactly these fields:
- total_requests: integer count of non-empty log lines.
- unique_ips: integer count of distinct client IP addresses, using the first token of each non-empty log line.
- top_path: string request path with the highest request count across the log.

Success criteria:
1. /app/report.json exists, contains valid JSON, and has exactly the fields total_requests, unique_ips, and top_path with the types described above.
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in /app/access.log.
4. top_path equals the most frequently requested path in /app/access.log.
