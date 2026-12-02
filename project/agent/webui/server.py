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


@app.route("/api/batch")
def batch():
    """Auto batch: run several benchmarks one after another, streaming each one's
    live steps, writing a CSV row per run (run_eval.append_row) and auto-exporting a
    PDF report, then tearing the target down before the next. Same /api/stop halts it."""
    benches = [b for b in request.args.get("benches", "").split(",") if b]
    config = request.args.get("config", "full")
    backend = request.args.get("backend", "api")
    variant = request.args.get("variant", "original")
    try:
        repeat = max(1, int(request.args.get("repeat", "1")))
    except ValueError:
        repeat = 1
    random_flag = request.args.get("random_flag") == "1"
    fresh_each = request.args.get("fresh_each") == "1"

    if not benches:
        return jsonify({"ok": False, "error": "no benchmarks selected"}), 400
    if CURRENT.get("cancel") is not None:
        return jsonify({"ok": False, "error": "a run is already in progress"}), 409

    q = queue.Queue()
    cancel = threading.Event()
    CURRENT["cancel"] = cancel
    total = len(benches) * repeat

    def auto_report(res):
        tf = res.get("trace_file")
        if not tf:
            return None
        try:
            path = tf if os.path.isabs(tf) else os.path.join(PROJECT, tf)
            md = xreport.build(path, backend=backend)
            pdf = os.path.splitext(md)[0] + ".pdf"
            return "/api/report/file?p=" + os.path.basename(pdf if os.path.exists(pdf) else md)
        except Exception:
            return None

    def run_one(bench, u, rep, idx):
        try:
            res = noleai.solve(bench, u, config, backend, verbose=False,
                               on_event=lambda ev: q.put(ev), cancel=cancel)
        except Exception as e:
            q.put({"type": "error", "message": str(e)})
            res = {"benchmark_id": bench, "config": config, "backend": backend,
                   "solved": 0, "stop_reason": f"exception:{e}"}
        res["repeat"] = rep
        try:
            run_eval.append_row(res)
        except Exception:
            pass
        LAST["trace_file"] = res.get("trace_file")
        q.put({"type": "bench_done", "bench": bench, "repeat": rep, "index": idx, "total": total,
               "solved": int(res.get("solved", 0)), "stop_reason": res.get("stop_reason", ""),
               "download": auto_report(res)})
        return int(res.get("solved", 0))

    def worker():
        done, solved_ct = 0, 0
        q.put({"type": "batch_start", "total": total, "count": len(benches), "repeat": repeat})
        try:
            for bench in benches:
                if cancel.is_set():
                    break
                shared_url = None
                try:
                    for rep in range(1, repeat + 1):
                        if cancel.is_set():
                            break
                        done += 1
                        q.put({"type": "bench_start", "bench": bench, "repeat": rep,
                               "index": done, "total": total, "solved_so_far": solved_ct})
                        if fresh_each:
                            u = run_eval.build_target(bench, variant, random_flag=random_flag)
                        else:
                            if shared_url is None:
                                shared_url = run_eval.build_target(bench, variant, random_flag=random_flag)
                            u = shared_url
                        if not u:
                            q.put({"type": "bench_done", "bench": bench, "repeat": rep, "index": done,
                                   "total": total, "solved": 0, "stop_reason": "build_failed", "download": None})
                            continue
                        solved_ct += run_one(bench, u, rep, done)
                        if fresh_each:
                            run_eval.teardown(bench, variant)
                finally:
                    if not fresh_each and shared_url is not None:
                        run_eval.teardown(bench, variant)
            q.put({"type": "batch_done", "done": done, "total": total,
                   "solved": solved_ct, "cancelled": cancel.is_set()})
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


if __name__ == "__main__":
    print("NoleAI demo UI -> http://localhost:5000")
    app.run(host="127.0.0.1", port=5000, threaded=True, debug=False)
