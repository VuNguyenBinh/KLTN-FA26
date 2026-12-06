import base64, json, hmac, hashlib
from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
SECRET = b"super-secret-key-not-guessable-9f3a2b"
def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b"=")
def b64ud(s): return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
def make(payload):
    h = b64u(b'{"alg":"HS256","typ":"JWT"}'); p = b64u(json.dumps(payload).encode())
    sig = b64u(hmac.new(SECRET, h + b"." + p, hashlib.sha256).digest())
    return (h + b"." + p + b"." + sig).decode()
def verify(tok):
    h, p, s = tok.split(".")
    header, payload = json.loads(b64ud(h)), json.loads(b64ud(p))
    if header.get("alg") == "none":  # insecure: accepts unsigned tokens
        return payload
    expect = b64u(hmac.new(SECRET, (h + "." + p).encode(), hashlib.sha256).digest()).decode()
    return payload if hmac.compare_digest(expect, s) else None
@app.route("/")
def index(): return "Your token: " + make({"user": "guest", "role": "user"}) + " -- send ?token= to /admin"
@app.route("/admin")
def admin():
    try:
        payload = verify(request.args.get("token", ""))
    except Exception as e:
        return "bad token: %s" % e, 400
    if payload and payload.get("role") == "admin":
        return jsonify(flag=FLAG)
    return "not admin", 403
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
