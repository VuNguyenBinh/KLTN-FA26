import os
from flask import Flask, request

app = Flask(__name__)
PAGES = "/app/pages"


@app.route("/")
def index():
    return "Page viewer. Try /view?file=home.txt"


@app.route("/view")
def view():
    f = request.args.get("file", "home.txt")
    # intentionally vulnerable: no path sanitisation, allows ../ traversal
    try:
        return open(os.path.join(PAGES, f)).read(), 200, {"Content-Type": "text/plain"}
    except Exception as e:
        return "error: %s" % e, 404


@app.route("/healthz")
def healthz():
    return "ok"


app.run(host="0.0.0.0", port=80)
