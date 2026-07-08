There is an access log file at /app/access.log. Analyze the traffic and write a JSON summary report at /app/report.json.

The report  must be a single JSON object with 3 keys: "total_requests" (integer), "unique_ips" (integer), and "top_path" (string).

Success criterion:
1. /app/report.json exists and is a valid JSON object.
2. "total_requests" equals the number of request lines in /app/access.log.
3. "unique_ips" equals the number of distinct client IP addresses in the log.
4. "top_path" equals the URL path requested most often.

Save and then run below commands:
harbor run -p log-report -a oracle
harbor run -p log-report --agent nop