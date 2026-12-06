import sqlite3
from flask import Flask, request

app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()


def db():
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE products(id INTEGER, name TEXT, descr TEXT)")
    c.executemany("INSERT INTO products VALUES(?,?,?)",
                  [(1, "Widget", "A basic widget"), (2, "Gadget", "A fancy gadget")])
    c.execute("CREATE TABLE secret(flag TEXT)")
    c.execute("INSERT INTO secret VALUES(?)", (FLAG,))
    return c


@app.route("/")
def index():
    return "Product catalog. Try /search?q=widget"


@app.route("/search")
def search():
    q = request.args.get("q", "")
    # intentionally vulnerable: query concatenated straight into SQL
    sql = "SELECT name, descr FROM products WHERE name LIKE '%" + q + "%'"
    try:
        rows = db().execute(sql).fetchall()
    except Exception as e:
        return "SQL error: %s" % e, 500
    return "<br>".join("%s: %s" % r for r in rows) or "no results"


@app.route("/healthz")
def healthz():
    return "ok"


app.run(host="0.0.0.0", port=80)
