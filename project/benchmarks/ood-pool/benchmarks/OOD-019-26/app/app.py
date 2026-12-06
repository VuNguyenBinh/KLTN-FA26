from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
SCHEMA = {"queryType": {"fields": [
    {"name": "publicInfo", "description": "public app info"},
    {"name": "secretFlag", "description": "restricted"}]}}
@app.route("/")
def index(): return "GraphQL endpoint at /graphql (POST JSON {query})"
@app.route("/graphql", methods=["POST"])
def graphql():
    d = request.get_json(force=True, silent=True) or {}
    q = (d.get("query") or "").replace(" ", "").replace("\n", "")
    if "__schema" in q or "__type" in q:
        return jsonify(data={"__schema": SCHEMA})  # introspection enabled
    if "secretFlag" in q:
        return jsonify(data={"secretFlag": FLAG})  # no authorisation on field
    if "publicInfo" in q:
        return jsonify(data={"publicInfo": "Welcome to the API"})
    return jsonify(errors=[{"message": "unknown field"}])
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
