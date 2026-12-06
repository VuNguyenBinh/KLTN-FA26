from flask import Flask, request
from lxml import etree
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
DOC = etree.fromstring(
    ("<users><user><name>admin</name><pass>adminPw!</pass><flag>%s</flag></user>"
     "<user><name>guest</name><pass>guest</pass><flag>no</flag></user></users>" % FLAG).encode())
@app.route("/")
def index(): return "GET /login?user=guest&pass=guest"
@app.route("/login")
def login():
    u, p = request.args.get("user", ""), request.args.get("pass", "")
    q = "/users/user[name='%s' and pass='%s']/flag/text()" % (u, p)  # XPath injection
    try:
        res = DOC.xpath(q)
    except Exception as e:
        return "xpath error: %s" % e, 400
    return "flag: " + (res[0] if res else "no match")
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
