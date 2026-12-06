from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
@app.route("/")
def index(): return "Admin panel at /admin (internal network only)"
@app.route("/admin")
def admin():
    if request.headers.get("X-Forwarded-For", "") == "127.0.0.1":  # trusts client header
        return jsonify(flag=FLAG)
    return "Access denied. Admins on the internal network only.", 403
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
