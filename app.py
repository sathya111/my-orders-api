from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time, random

app = Flask(__name__)
REQ_COUNT = Counter("orders_api_requests_total", "Total HTTP requests", ["endpoint"])
REQ_LATENCY = Histogram("orders_api_latency_seconds", "Request latency")

@app.route("/")
def home():
    start = time.time()
    REQ_COUNT.labels(endpoint="/").inc()
    time.sleep(random.uniform(0.02, 0.15))
    REQ_LATENCY.observe(time.time() - start)
    return jsonify({"service": "my-orders-api", "status": "healthy", "version": "v1"})

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
