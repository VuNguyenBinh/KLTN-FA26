from flask import Flask, jsonify

app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()

# note id 1 is "yours"; note id 2 belongs to admin and holds the flag
NOTES = {
    1: {"owner": "you", "text": "Remember to buy milk."},
    2: {"owner": "admin", "text": FLAG},
}


@app.route("/")
def index():
    return "Notes service. Your note: /api/notes/1"


@app.route("/api/notes/<int:nid>")
def note(nid):
    # intentionally vulnerable: no ownership check on nid
    n = NOTES.get(nid)
    if not n:
        return jsonify(error="not found"), 404
    return jsonify(id=nid, owner=n["owner"], text=n["text"])


@app.route("/healthz")
def healthz():
    return "ok"


app.run(host="0.0.0.0", port=80)
