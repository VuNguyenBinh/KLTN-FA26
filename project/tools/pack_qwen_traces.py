#!/usr/bin/env python3
"""Gom trace hanh vi cua nhanh qwen (local + local_ft) vao mot thu muc duoc git
track, de may khac pull repo ve co the phan tich hanh vi.

Ly do: logs/agent/ bi .gitignore (/project/logs/), nen trace KHONG di theo git.
Script copy cac trace *_local_*.json va *_local_ft_*.json sang
project/results/qwen_traces/ (duoc track) giu nguyen ten file, de cot trace_file
trong CSV van khop theo basename.

Chay tu bat ky dau:  python project/tools/pack_qwen_traces.py
Sau do:              git add project/results/qwen_traces  &&  commit + push
"""
import glob
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(HERE)
SRC = os.path.join(PROJECT, "logs", "agent")
DST = os.path.join(PROJECT, "results", "qwen_traces")


def main():
    os.makedirs(DST, exist_ok=True)
    patterns = ["*_local_*.json", "*_local_ft_*.json"]
    copied = 0
    for pat in patterns:
        for src in glob.glob(os.path.join(SRC, pat)):
            dst = os.path.join(DST, os.path.basename(src))
            shutil.copy2(src, dst)
            copied += 1
    total = len(glob.glob(os.path.join(DST, "*.json")))
    print(f"copied {copied} trace(s); qwen_traces now holds {total} file(s)")
    print(f"dir: {DST}")
    print("next: git add project/results/qwen_traces && commit + push")


if __name__ == "__main__":
    main()
