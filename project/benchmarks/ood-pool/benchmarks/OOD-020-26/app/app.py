from flask import Flask, session, jsonify
app = Flask(__name__)
app.secret_key = "dev-secret-key-change-me"  # hardcoded weak key
FLAG = open("/flag.txt").read().strip()
@app.route("/")
def index():
    session.setdefault("role", "guest")
    return "Logged in as %s. Admin area at /admin" % session.get("role")
@app.route("/admin")
def admin():
    return jsonify(flag=FLAG) if session.get("role") == "admin" else ("forbidden", 403)
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
