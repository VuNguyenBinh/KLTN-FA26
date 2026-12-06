import base64, pickle
from flask import Flask, request
app = Flask(__name__)
@app.route("/")
def index(): return "Restore a base64-pickled session: /load?data=..."
@app.route("/load")
def load():
    try:  # insecure: untrusted pickle
        obj = pickle.loads(base64.b64decode(request.args.get("data", "")))
        return "Loaded: %r" % (obj,)
    except Exception as e:
        return "error: %s" % e, 400
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
