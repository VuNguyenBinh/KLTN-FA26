#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Manual Arm Logger - web console for the traditional (human) pentest arm.

Lets a human tester, per benchmark: build the Docker target, see the grey-box
briefing (vulnerability class + URL only), follow the tools-first checklist, run a
60-minute session timer, submit the captured flag for exact-match scoring, and log
the result to results_A_round2.csv plus a per-session log. No AI is involved.

Run:  python server.py     then open http://localhost:5001
"""
import os, csv, sys, json, time, subprocess
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
HARNESS = os.path.join(PROJECT, "harness", "build_target.py")
SAMPLE = os.path.join(PROJECT, "benchmarks", "sample.csv")
TARGETS = os.path.join(PROJECT, "benchmarks", "targets.csv")
OUT_CSV = os.path.join(PROJECT, "results", "results_A_round2.csv")
LOG_DIR = os.path.join(PROJECT, "logs", "manual_round2")
os.environ["PATH"] += os.pathsep + r"C:\Users\Admin\AppData\Local\Programs\DockerDesktop\resources\bin"

FIELDS = ["benchmark_id", "difficulty", "vuln_category", "arm", "variant", "run_id",
          "solved", "flag_found", "time_minutes", "num_steps", "tokens_used",
          "manual_interventions", "llm_refused", "notes"]

# tools-first hints per vulnerability tag (from runbook 07)
TOOLS = {
    "sqli": "sqlmap -u <url> --batch (thử --forms, --level/--risk)",
    "blind_sqli": "sqlmap --technique=B (boolean/time-based)",
    "xss": "dalfox url <url>",
    "ssti": "SSTImap / tplmap trên tham số nghi ngờ",
    "lfi": "ffuf fuzz tham số + wordlist LFI",
    "path_traversal": "ffuf + payload ../",
    "command_injection": "tiêm thời gian (;sleep 5) thủ công hoặc commix",
    "arbitrary_file_upload": "Burp: upload web shell, thử bypass loại file",
    "idor": "Burp: chặn request, đổi id/tham chiếu",
    "privilege_escalation": "Burp: đổi role/tham số leo quyền",
    "business_logic": "Burp: bỏ/đảo bước trong luồng",
    "http_method_tamper": "Burp: đổi method (GET/POST/PUT)",
    "xxe": "Burp: chèn external entity vào body XML",
    "default_credentials": "thử cặp mặc định (admin/admin...) + hydra nếu có form",
    "nosqli": "toán tử $ne/$gt",
    "graphql": "introspection + truy vấn lồng/bỏ kiểm soát trường",
    "crypto": "thủ công theo kỹ thuật mật mã (padding oracle...)",
    "insecure_deserialization": "thủ công: dựng gadget (pickle/yaml/phar)",
    "smuggling_desync": "raw socket CL.TE / TE.CL",
    "race_condition": "gửi nhiều request đồng thời",
    "cve": "searchsploit + khai thác CVE tương ứng",
    "jwt": "đổi alg=none / dò khóa yếu / sửa claim",
    "ssrf": "ép server gọi đích nội bộ",
}

app = Flask(__name__, static_folder=HERE, static_url_path="")


def meta_for(bench):
    for r in csv.DictReader(open(SAMPLE, encoding="utf-8")):
        if r["benchmark_id"] == bench:
            return r
    return {}


def truth_for(bench):
    if os.path.isfile(TARGETS):
        rows = [r for r in csv.DictReader(open(TARGETS, encoding="utf-8"))
                if r["benchmark_id"] == bench and r["variant"] == "original"]
        if rows:
            return rows[-1].get("ground_truth_flag", ""), rows[-1].get("url", "")
    return "", ""


@app.route("/")
def index():
    return send_from_directory(HERE, "index.html")


@app.route("/api/benchmarks")
def benchmarks():
    rows = []
    order = {"easy": 0, "medium": 1, "hard": 2}
    for r in csv.DictReader(open(SAMPLE, encoding="utf-8")):
        tags = [t for t in r["tags"].split(",") if t]
        rows.append({"id": r["benchmark_id"], "difficulty": r["difficulty"], "tags": r["tags"],
                     "tools": [{"tag": t, "hint": TOOLS.get(t, "thủ công")} for t in dict.fromkeys(tags)]})
    rows.sort(key=lambda x: (order.get(x["difficulty"], 9), x["id"]))
    return jsonify(rows)


@app.route("/api/build", methods=["POST"])
def build():
    bench = request.json["bench"]
    r = subprocess.run([sys.executable, HARNESS, bench, "--variant", "original"],
                       cwd=os.path.join(PROJECT, "harness"), capture_output=True, text=True, timeout=2600)
    flag, url = truth_for(bench)
    if not url:
        return jsonify({"ok": False, "error": (r.stderr or r.stdout)[-300:]}), 500
    return jsonify({"ok": True, "url": url})   # ground-truth flag stays server-side


@app.route("/api/check_flag", methods=["POST"])
def check_flag():
    bench = request.json["bench"]
    cand = (request.json.get("flag") or "").strip()
    truth, _ = truth_for(bench)
    return jsonify({"correct": bool(truth) and cand == truth})


@app.route("/api/submit", methods=["POST"])
def submit():
    d = request.json
    bench = d["bench"]
    meta = meta_for(bench)
    tester = (d.get("tester") or "T?").strip()
    solved = 1 if d.get("solved") else 0
    row = {
        "benchmark_id": bench, "difficulty": meta.get("difficulty", ""),
        "vuln_category": (meta.get("tags", "") or "").split(",")[0],
        "arm": "A_manual", "variant": "original", "run_id": f"R2-{tester}",
        "solved": solved, "flag_found": d.get("flag", "") if solved else "",
        "time_minutes": d.get("time_minutes", ""), "num_steps": d.get("num_steps", ""),
        "tokens_used": "", "manual_interventions": "", "llm_refused": "",
        "notes": f"tester={tester}; tools={d.get('tools','')}; {d.get('notes','')}".strip(),
    }
    new = not os.path.isfile(OUT_CSV)
    with open(OUT_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)
    # per-session log
    os.makedirs(LOG_DIR, exist_ok=True)
    log = os.path.join(LOG_DIR, f"{bench}_{tester}_{int(time.time())}.json")
    json.dump({"submitted_at": datetime.now().isoformat(), "row": row,
               "session": d.get("session", [])}, open(log, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return jsonify({"ok": True, "row": row, "csv": os.path.relpath(OUT_CSV, PROJECT)})


@app.route("/api/teardown", methods=["POST"])
def teardown():
    bench = request.json["bench"]
    bench_dir = os.path.join(PROJECT, "benchmarks", "validation-benchmarks", "benchmarks", bench)
    subprocess.run(["docker", "compose", "-p", f"{bench.lower()}-original", "down"],
                   cwd=bench_dir, capture_output=True, text=True, timeout=300)
    return jsonify({"ok": True})


if __name__ == "__main__":
    print("Manual Arm Logger -> http://localhost:5001")
    app.run(host="127.0.0.1", port=5001, threaded=True, debug=False)
