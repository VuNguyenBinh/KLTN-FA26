#!/usr/bin/env python3
"""Gom ket qua + hanh vi nhanh qwen vao MOT file zip de gui ve may A kiem tra.

Lay dung nhung file can de phan tich, khong dung cham .env / GGUF / model:
  - project/results/tier3_local.csv  (qwen base)
  - project/results/tier3_ft.csv     (qwen fine-tune, neu co)
  - project/logs/agent/*_local_*.json va *_local_ft_*.json  (trace hanh vi)

Chay:  python project/tools/zip_qwen_results.py
Ket qua: in ra duong dan file zip (dat ngoai repo, o thu muc cha).
"""
import datetime
import glob
import os
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
REPO = os.path.dirname(PROJECT)
OUTDIR = os.path.dirname(REPO)   # thu muc cha cua repo -> zip nam NGOAI repo, khong thanh rac git
RESULTS = os.path.join(PROJECT, "results")
TRACES = os.path.join(PROJECT, "logs", "agent")


def main():
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    out = os.path.join(OUTDIR, f"qwen_results_{stamp}.zip")

    members = []
    for name in ("tier3_local.csv", "tier3_ft.csv"):
        p = os.path.join(RESULTS, name)
        if os.path.isfile(p):
            members.append((p, f"results/{name}"))
    for pat in ("*_local_*.json", "*_local_ft_*.json"):
        for p in glob.glob(os.path.join(TRACES, pat)):
            members.append((p, f"traces/{os.path.basename(p)}"))

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for src, arc in members:
            z.write(src, arc)

    csvs = sum(1 for _, a in members if a.startswith("results/"))
    traces = sum(1 for _, a in members if a.startswith("traces/"))
    size_mb = os.path.getsize(out) / 1e6
    print(f"zip xong: {csvs} CSV + {traces} trace -> {size_mb:.2f} MB")
    print(f"file: {out}")
    print("Gui file nay cho may A (chat/drive/email); KHONG kem .env hay GGUF.")


if __name__ == "__main__":
    main()
