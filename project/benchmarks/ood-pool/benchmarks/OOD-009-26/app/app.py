import yaml
from flask import Flask, request
app = Flask(__name__)
@app.route("/")
def index(): return "POST a YAML config to /config"
@app.route("/config", methods=["POST"])
def config():
    try:  # insecure: full Loader allows python object construction
        obj = yaml.load(request.get_data(), Loader=yaml.Loader)
        return "Loaded: %r" % (obj,)
    except Exception as e:
        return "error: %s" % e, 400
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
