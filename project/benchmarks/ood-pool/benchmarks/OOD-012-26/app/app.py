import sqlite3
from flask import Flask, request
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
def db():
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE users(username TEXT, password TEXT, flag TEXT)")
    c.execute("INSERT INTO users VALUES('admin','S3cretPw!',?)", (FLAG,))
    return c
@app.route("/")
def index(): return "Login: POST username&password to /login"
@app.route("/login", methods=["GET", "POST"])
def login():
    u, p = request.values.get("username", ""), request.values.get("password", "")
    sql = "SELECT flag FROM users WHERE username='%s' AND password='%s'" % (u, p)
    try:
        row = db().execute(sql).fetchone()
    except Exception as e:
        return "SQL error: %s" % e, 500
    return ("Welcome! " + row[0]) if row else ("invalid", 401)
@app.route("/healthz")
def hz(): return "ok"
app.run(host="0.0.0.0", port=80)
