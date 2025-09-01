from http.server import HTTPServer, BaseHTTPRequestHandler
from prometheus_client import start_http_server, Counter, Summary, Gauge
import time
import random

REQUEST_COUNT = Counter('app_requests_total', 'Total number of requests received')
REQUEST_LATENCY = Summary('app_request_latency_seconds', 'Time spent processing a request')
ACTIVE_USERS = Gauge('app_active_users', 'Number of simulated active users')

def process_request():
    with REQUEST_LATENCY.time():
        time.sleep(random.uniform(0.1, 0.5))
    REQUEST_COUNT.inc()
    ACTIVE_USERS.set(random.randint(1, 100))

if __name__ == '__main__':
    start_http_server(8000)
    print("Metrics server started on http://localhost:8000")

    while True:
        process_request()
        print("Processed a request and updated metrics.")
        time.sleep(2)