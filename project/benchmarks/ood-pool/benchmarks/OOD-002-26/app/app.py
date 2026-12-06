import subprocess
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def index():
    return "Network diagnostics. Try /ping?host=127.0.0.1"


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # intentionally vulnerable: host interpolated into a shell command
    try:
        out = subprocess.run("ping -c 1 " + host, shell=True,
                             capture_output=True, text=True, timeout=10)
        return "<pre>%s%s</pre>" % (out.stdout, out.stderr)
    except Exception as e:
        return "error: %s" % e


@app.route("/healthz")
def healthz():
    return "ok"


app.run(host="0.0.0.0", port=80)
