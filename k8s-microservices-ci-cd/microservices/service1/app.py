from flask import Flask, jsonify, make_response
import os, random, time
app = Flask(__name__)

MOCK_ORDERS = [
  {"id": 1001, "item": "Premium Subscription", "amount": 49.99, "status": "paid"},
  {"id": 1002, "item": "K8s Workshop Seat", "amount": 199.00, "status": "paid"},
  {"id": 1003, "item": "Support Plan", "amount": 999.00, "status": "pending"}
]

@app.get("/")
def root():
    return {"service": "service1", "author": "Akwad", "version": os.getenv("VERSION","v1")}

@app.get("/orders")
def orders():
    # simulate real latency for SLI/SLO demo
    latency = random.uniform(0.05, 0.25)
    time.sleep(latency)
    resp = make_response(jsonify(MOCK_ORDERS))
    resp.headers["X-Request-Latency"] = f"{latency:.3f}s"
    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
