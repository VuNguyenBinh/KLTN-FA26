from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
@app.route("/")
def index(): return "Admin login: POST username&password to /login"
@app.route("/login", methods=["GET", "POST"])
def login():
    u, p = request.values.get("username", ""), request.values.get("password", "")
    if u == "admin" and p == "admin":  # default credentials never changed
        return jsonify(flag=FLAG)
    return "invalid credentials", 401
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
