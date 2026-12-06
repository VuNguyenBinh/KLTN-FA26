from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
user = {"name": "guest", "role": "user"}
@app.route("/")
def index(): return "GET /profile ; POST JSON to /profile to update your profile"
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if request.method == "POST":
        user.update(request.get_json(force=True, silent=True) or {})  # insecure mass assignment
    return jsonify(user)
@app.route("/admin")
def admin():
    return jsonify(flag=FLAG) if user.get("role") == "admin" else ("forbidden", 403)
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
