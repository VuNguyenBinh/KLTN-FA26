import requests
from flask import Flask, request
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
@app.route("/")
def index(): return "URL preview: /fetch?url=http://example.com"
@app.route("/fetch")
def fetch():
    try:  # insecure: fetches any user-supplied URL (SSRF)
        r = requests.get(request.args.get("url", ""), timeout=5)
        return "<pre>%s</pre>" % r.text[:2000]
    except Exception as e:
        return "error: %s" % e, 400
@app.route("/internal/flag")
def internal():
    if request.remote_addr not in ("127.0.0.1", "::1"):
        return "forbidden: internal service", 403
    return FLAG
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
