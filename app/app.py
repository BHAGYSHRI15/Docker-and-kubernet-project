import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)
cache = redis.Redis(host=os.getenv("REDIS_HOST", "redis"),
                    port=int(os.getenv("REDIS_PORT", "6379")),
                    decode_responses=True)

@app.route("/")
def home():
    hits = cache.incr("hits")
    return jsonify(message=os.getenv("APP_MESSAGE", "Hello from Docker & Kubernetes!"),
                   visits=hits,
                   pod=os.getenv("HOSTNAME", "local"))

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
