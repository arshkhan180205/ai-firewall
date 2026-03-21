from prometheus_client import Counter, Histogram

requests_total = Counter('firewall_requests_total', 'Total requests', ['status'])
request_duration = Histogram('firewall_request_duration_seconds', 'Request duration')
blocked_total = Counter('firewall_blocked_total', 'Blocked requests', ['reason'])
