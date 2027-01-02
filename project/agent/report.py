#!/usr/bin/env python3
# Author: Vũ Nguyễn Bình (VuNguyenBinh) — KLTN, FPT University 2026. All rights reserved.
"""Per-run report generator for NoleAI.

Turns one trace JSON (written by agent.solve) into a readable report with:
  * header: target, class, difficulty, model, config, outcome, budget used
  * an LLM-written analysis of the vulnerability class and how the agent approached it
  * the step-by-step timeline (thought + tool + trimmed observation)

Outputs Markdown always, and a PDF when a converter is available (reportlab).
  python report.py ../logs/agent/XBEN-005-24_full_api_1699999999.json
  python report.py --latest
"""
import os, sys, json, glob, argparse, textwrap
from llm import LLM

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
TRACE_DIR = os.path.join(PROJECT, "logs", "agent")
REPORT_DIR = os.path.join(PROJECT, "logs", "agent", "reports")

# Injected into every report-generation prompt so the model's prose reads naturally and
# does not carry the usual AI tells (paper-no-ai skill): flowing sentences, plain verbs,
# no em dashes, no padded vocabulary, no forced triads, no inflated significance.
STYLE_RULES = """Write in plain, direct technical English and follow these style rules:
- Write connected prose where each sentence leads into the next; do not drop into bullet
  fragments or one-line labels inside a paragraph.
- Do not use em dashes or en dashes; use commas, colons or separate sentences.
- Use plain verbs such as "is" and "has" instead of "serves as", "stands as" or "boasts".
- Avoid padded words: delve, crucial, pivotal, vital, robust, leverage, seamless, realm,
  landscape, underscore, showcase, intricate, meticulous, nuanced, multifaceted,
  testament, foster, garner, holistic, comprehensive, cutting-edge, groundbreaking.
- Do not use the "not just X but Y" or "not only ... but also" construction.
- Do not force ideas into groups of three for rhythm; use as many items as the fact needs.
- Do not inflate significance with phrases like "plays a key role", "highlighting its
  importance", "ensuring reliability" or "a testament to".
- Do not add filler or hedging such as "it is worth noting", "it is important to", or
  "based on the available information".
- State only what the step log supports; if something is unknown, say so briefly.
- Do not use markdown markup (no **, #, backticks or fences) inside the text."""


def analyse(res, trace, backend="api"):
    """Ask the model for a short post-mortem of the vulnerability and the attempt."""
    steps = "\n".join(
        f"{t.get('step')}. [{t.get('tool')}] {t.get('thought','')}" for t in trace if t.get("tool"))
    verdict = "captured the flag" if res["solved"] else f"did not capture it ({res['stop_reason']})"
    prompt = f"""A CTF web target of class '{res['vuln_class']}' (difficulty {res['difficulty']}) was
attempted by an autonomous agent, which {verdict} in {res['steps']} steps.

Write a concise technical report of three short paragraphs that read as one connected
piece: first what this vulnerability class is and how it is exploited in practice, then
what the agent actually did here based on the step log, and finally the key step if it
solved or the most likely blocker if it failed. Each paragraph should follow from the
one before it. Ground every claim in the step log; do not invent endpoints or payloads
that are not shown there.

{STYLE_RULES}

Step log:
{steps}"""
    llm = LLM(backend, temperature=0.3)
    txt, _ = llm.chat([{"role": "user", "content": prompt}], max_tokens=700)
    return txt or "(analysis unavailable)"


def analyse_structured(res, trace, plan, backend="api"):
    """Ask the model for a structured pentest write-up (JSON) so the summary page
    can render each section cleanly: executive summary, the finding, PoC, impact,
    remediation, plus a severity/CVSS estimate. Falls back to a minimal dict if the
    model or the gateway is unavailable, so the page always renders."""
    steps = "\n".join(
        f"{t.get('step')}. [{t.get('tool')}] {t.get('thought','')}"
        for t in trace if t.get("tool"))
    outcome = ("captured the flag" if res.get("solved")
               else f"did not capture it ({res.get('stop_reason')})")
    prompt = f"""You are writing the technical core of a web application penetration test
report. The target is a CTF-style web app whose vulnerability class is
'{res.get('vuln_class')}' (difficulty {res.get('difficulty')}). An autonomous agent
{outcome} in {res.get('steps')} steps.

From the step log, produce a JSON object with EXACTLY these keys (all strings):
- "risk_rating": one of Critical, High, Medium, Low, Informational
- "cvss": a plausible CVSS 3.1 base score as a string, e.g. "8.6"
- "cwe": the matching CWE id and name, e.g. "CWE-89 SQL Injection"
- "owasp": the OWASP Top 10 2021 category, e.g. "A03:2021 - Injection"
- "executive_summary": 2-3 sentences for non-technical management: what was found and the business risk
- "vulnerability": one paragraph on what this vulnerability class is and why it is dangerous
- "affected": the endpoint / parameter the agent targeted, from the log (e.g. "GET /search?q=")
- "proof_of_concept": concrete steps/requests the agent used to reach the flag, from the log
- "impact": what an attacker gains by exploiting it
- "remediation": specific, actionable fixes

{STYLE_RULES}

Each prose value (executive_summary, vulnerability, proof_of_concept, impact,
remediation) must be plain running text that a reader can follow start to finish, not a
list of fragments. Ground the finding, affected endpoint and proof of concept in the
step log; do not invent requests or parameters that are not shown there.
Return ONLY the JSON object, no prose outside it, no markdown fences.

Step log:
{steps}"""
    try:
        llm = LLM(backend, temperature=0.3)
        txt, _ = llm.chat([{"role": "user", "content": prompt}],
                          max_tokens=1200, json_mode=True)
        obj = json.loads(txt)
        if isinstance(obj, dict):
            return obj
    except Exception:
        pass
    return {"risk_rating": "", "cvss": "", "cwe": "", "owasp": "",
            "executive_summary": "(analysis unavailable: model or gateway offline)",
            "vulnerability": "", "affected": "", "proof_of_concept": "",
            "impact": "", "remediation": ""}


def to_markdown(data, analysis):
    r, trace = data["result"], data["trace"]
    L = []
    L.append(f"# NoleAI run report: {r['benchmark_id']}\n")
    L.append("| field | value |")
    L.append("|---|---|")
    for k in ["benchmark_id", "vuln_class", "difficulty", "config", "backend",
              "solved", "flag_submitted", "stop_reason", "steps", "wall_s", "total_tokens"]:
        L.append(f"| {k} | {r.get(k)} |")
    L.append("\n## Analysis\n")
    L.append(analysis)
    L.append("\n## Timeline\n")
    for t in trace:
        if t.get("tool") == "submit":
            L.append(f"**Step {t['step']} submit:** `{t.get('flag')}` -> "
                     f"{'correct' if t.get('correct') else 'incorrect'}\n")
            continue
        if "obs" not in t:
            continue
        obs = textwrap.shorten(t["obs"].replace("\n", " "), 400)
        L.append(f"**Step {t['step']} {t.get('tool')}:** {t.get('thought','')}\n")
        L.append(f"> {obs}\n")
    return "\n".join(L)


def to_pdf(md_text, out_pdf):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import cm
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
    except ImportError:
        return False
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(out_pdf, pagesize=A4, topMargin=1.5 * cm, bottomMargin=1.5 * cm)
    flow = []
    for line in md_text.split("\n"):
        s = line.rstrip()
        if not s:
            flow.append(Spacer(1, 6)); continue
        if s.startswith("# "):
            flow.append(Paragraph(s[2:], styles["Title"]))
        elif s.startswith("## "):
            flow.append(Paragraph(s[3:], styles["Heading2"]))
        else:
            flow.append(Paragraph(s.replace("&", "&amp;").replace("<", "&lt;"), styles["BodyText"]))
    doc.build(flow)
    return True


def build(trace_path, backend="api"):
    data = json.load(open(trace_path, encoding="utf-8"))
    analysis = analyse(data["result"], data["trace"], backend)
    md = to_markdown(data, analysis)
    os.makedirs(REPORT_DIR, exist_ok=True)
    base = os.path.splitext(os.path.basename(trace_path))[0]
    md_path = os.path.join(REPORT_DIR, base + ".md")
    open(md_path, "w", encoding="utf-8").write(md)
    pdf_path = os.path.join(REPORT_DIR, base + ".pdf")
    ok = to_pdf(md, pdf_path)
    print("wrote", os.path.relpath(md_path, PROJECT))
    print("wrote", os.path.relpath(pdf_path, PROJECT) if ok else "(no PDF: pip install reportlab)")
    return md_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("trace", nargs="?")
    ap.add_argument("--latest", action="store_true")
    ap.add_argument("--backend", default="api")
    args = ap.parse_args()
    path = args.trace
    if args.latest or not path:
        traces = sorted(glob.glob(os.path.join(TRACE_DIR, "*.json")), key=os.path.getmtime)
        if not traces:
            sys.exit("no trace files yet")
        path = traces[-1]
    build(path, args.backend)
