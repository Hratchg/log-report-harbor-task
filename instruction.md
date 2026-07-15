# Access-log summary report

An Apache-style access log is at `/app/access.log`. Each line begins with the
client IP address and contains a quoted request line, for example:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Analyze the traffic and write a JSON summary to `/app/report.json`. The report
must be a single JSON object with exactly these keys:

- `total_requests` (integer): the number of non-empty request lines in the log.
- `unique_ips` (integer): the count of distinct client IP addresses (the first
  whitespace-separated field of each line).
- `top_path` (string): the request path (the second token inside the quoted
  request line) that appears most often across all requests.

## Success criteria

1. `/app/report.json` exists and parses as a JSON object.
2. `total_requests` equals the number of non-empty request lines in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the single most-requested path.
