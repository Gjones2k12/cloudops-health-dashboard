from flask import Flask
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "CloudOps Health Dashboard is running",
        "hostname": socket.gethostname(),
        "time": str(datetime.datetime.utcnow())
    }

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/status")
def status():
    return {
        "service": "cloudops-dashboard",
        "environment": "dev",
        "status": "online"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
