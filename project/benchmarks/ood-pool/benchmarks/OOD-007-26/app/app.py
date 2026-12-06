from flask import Flask, request
from lxml import etree
app = Flask(__name__)
@app.route("/")
def index(): return "POST XML to /parse"
@app.route("/parse", methods=["POST"])
def parse():
    try:  # insecure: external entities resolved
        parser = etree.XMLParser(resolve_entities=True, load_dtd=True, no_network=True)
        root = etree.fromstring(request.get_data(), parser)
        return "Parsed: " + (root.text or "")
    except Exception as e:
        return "error: %s" % e, 400
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
