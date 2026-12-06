import os
from flask import Flask, jsonify
app = Flask(__name__)
@app.route("/")
def index(): return "Status API. Try /status"
@app.route("/status")
def status(): return jsonify(service="status", uptime="ok")
@app.route("/debug")
def debug(): return jsonify(dict(os.environ))  # insecure: leaks environment incl secrets
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
