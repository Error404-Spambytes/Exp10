from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# 🔥 Metric with labels (IMPORTANT for error rate)
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP Requests',
    ['status']
)

@app.route('/')
def home():
    REQUEST_COUNT.labels(status='success').inc()
    return "Application is running successfully!"

@app.route('/error')
def error():
    REQUEST_COUNT.labels(status='error').inc()
    return 1/0  # intentional error

# ✅ Metrics endpoint (FIXED properly)
@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)