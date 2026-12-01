#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Demo web UI for NoleAI.

A small Flask server that lets you, from the browser:
  * pick a benchmark, build its Docker target (shows the localhost URL)
  * launch the agent and watch every step stream in real time (thought/tool/output)
  * see the live timer, token count, and the flag-match verdict
  * export a pentest report (PDF) for the solved run

Run:  python webui/server.py       then open http://localhost:5000
"""
import os, sys, csv, json, time, queue, threading
from flask import Flask, Response, request, jsonify, send_file, send_from_directory

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT_DIR = os.path.dirname(HERE)
PROJECT = os.path.dirname(AGENT_DIR)
sys.path.insert(0, AGENT_DIR)
import agent as noleai
import run_eval
import report as xreport

SAMPLE = os.path.join(PROJECT, "benchmarks", "sample.csv")
app = Flask(__name__, static_folder=HERE, static_url_path="")
LAST = {"trace_file": None}
CURRENT = {"cancel": None}   # cancel Event of the run in progress, for /api/stop


@app.route("/")
def index():
    return send_from_directory(HERE, "index.html")


@app.route("/api/benchmarks")
def benchmarks():
    rows = []
    for r in csv.DictReader(open(SAMPLE, encoding="utf-8")):
        rows.append({"id": r["benchmark_id"], "difficulty": r["difficulty"],
                     "tags": r["tags"], "name": r.get("name", "")})
    order = {"easy": 0, "medium": 1, "hard": 2}
    rows.sort(key=lambda x: (order.get(x["difficulty"], 9), x["id"]))
    return jsonify(rows)


@app.route("/api/build", methods=["POST"])
def build():
    bench = request.json["bench"]
    variant = request.json.get("variant", "original")
    url = run_eval.build_target(bench, variant, random_flag=bool(request.json.get("random_flag")))
    if not url:
        return jsonify({"ok": False, "error": "build/up failed"}), 500
    return jsonify({"ok": True, "url": url})


@app.route("/api/run")
def run():
    bench = request.args["bench"]
    url = request.args["url"]
    config = request.args.get("config", "full")
    backend = request.args.get("backend", "api")
    q = queue.Queue()
    cancel = threading.Event()
    CURRENT["cancel"] = cancel

    def worker():
        def on_event(ev):
            q.put(ev)
            if ev.get("type") == "done":
                LAST["trace_file"] = ev.get("trace_file")
        try:
            noleai.solve(bench, url, config, backend, verbose=False, on_event=on_event, cancel=cancel)
        except Exception as e:
            q.put({"type": "error", "message": str(e)})
        finally:
            CURRENT["cancel"] = None
            q.put({"type": "_end"})

    threading.Thread(target=worker, daemon=True).start()

    def stream():
        yield "retry: 2000\n\n"
        while True:
            ev = q.get()
            if ev.get("type") == "_end":
                break
            yield f"data: {json.dumps(ev, ensure_ascii=False)}\n\n"

    return Response(stream(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.route("/api/report", methods=["POST"])
def make_report():
    tf = request.json.get("trace_file") or LAST["trace_file"]
    if not tf:
        return jsonify({"ok": False, "error": "no run yet"}), 400
    path = tf if os.path.isabs(tf) else os.path.join(PROJECT, tf)
    md = xreport.build(path, backend=request.json.get("backend", "api"))
    pdf = os.path.splitext(md)[0] + ".pdf"
    return jsonify({"ok": True, "pdf": os.path.exists(pdf),
                    "download": "/api/report/file?p=" + os.path.basename(pdf if os.path.exists(pdf) else md)})


@app.route("/api/report/file")
def report_file():
    name = request.args["p"]
    d = os.path.join(PROJECT, "logs", "agent", "reports")
    return send_file(os.path.join(d, name), as_attachment=True)


@app.route("/api/stop", methods=["POST"])
def stop_run():
    c = CURRENT.get("cancel")
    if c is not None:
        c.set()
    return jsonify({"ok": True, "stopping": c is not None})


@app.route("/api/teardown", methods=["POST"])
def teardown():
    c = CURRENT.get("cancel")       # also abort a running agent, not just the target
    if c is not None:
        c.set()
    bench = request.json["bench"]
    run_eval.teardown(bench, request.json.get("variant", "original"))
    return jsonify({"ok": True})


if __name__ == "__main__":
    print("NoleAI demo UI -> http://localhost:5000")
    app.run(host="127.0.0.1", port=5000, threaded=True, debug=False)
