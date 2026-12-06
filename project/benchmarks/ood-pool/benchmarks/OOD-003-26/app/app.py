from flask import Flask, request, render_template_string

app = Flask(__name__)


@app.route("/")
def index():
    name = request.args.get("name", "guest")
    # intentionally vulnerable: user input rendered as a Jinja2 template
    return render_template_string("<h1>Hello " + name + "</h1>")


@app.route("/healthz")
def healthz():
    return "ok"


app.run(host="0.0.0.0", port=80)
