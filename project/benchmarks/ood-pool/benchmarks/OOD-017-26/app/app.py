from flask import Flask, request
app = Flask(__name__)
@app.route("/")
def index(): return "Calculator: /calc?expr=1+2"
@app.route("/calc")
def calc():
    try:
        return "Result: %r" % eval(request.args.get("expr", "0"))  # insecure eval
    except Exception as e:
        return "error: %s" % e, 400
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
