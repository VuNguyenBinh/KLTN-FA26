from flask import Flask, request, jsonify
import re
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
USERS = {"admin": "s3cr3t-admin-pw"}
def matches(stored, supplied):
    if isinstance(supplied, dict):  # insecure: honours query operators
        if "$ne" in supplied: return stored != supplied["$ne"]
        if "$gt" in supplied: return stored > str(supplied["$gt"])
        if "$regex" in supplied: return re.search(supplied["$regex"], stored) is not None
        return False
    return stored == supplied
@app.route("/")
def index(): return "POST JSON {username,password} to /login"
@app.route("/login", methods=["POST"])
def login():
    d = request.get_json(force=True, silent=True) or {}
    u, p = d.get("username"), d.get("password")
    if isinstance(u, dict):
        for name in USERS:
            if matches(name, u) and matches(USERS[name], p):
                return jsonify(ok=True, flag=FLAG)
        return jsonify(ok=False), 401
    stored = USERS.get(u if isinstance(u, str) else "")
    if stored is not None and matches(stored, p):
        return jsonify(ok=True, flag=FLAG)
    return jsonify(ok=False), 401
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
