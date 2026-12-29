#!/usr/bin/env python3
"""Audit AGENTS.md for line/token bloat and duplicate headings."""
import argparse
import json
import re
import sys


def audit(path, max_lines, max_tokens):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        txt = f.read()
    lines = txt.splitlines()
    tokens = max(1, (len(txt) + 3) // 4) if txt else 0
    headings = [re.sub(r"\s+", " ", ln.strip().lower()) for ln in lines if ln.strip().startswith("#")]
    dups = sorted({h for h in headings if headings.count(h) > 1})
    issues = []
    if len(lines) > max_lines:
        issues.append(f"line_count {len(lines)} > max_lines {max_lines}")
    if tokens > max_tokens:
        issues.append(f"est_tokens {tokens} > max_tokens {max_tokens}")
    if dups:
        issues.append(f"duplicate_headings: {dups}")
    return {"file": path, "lines": len(lines), "est_tokens": tokens, "duplicate_headings": dups, "passed": not issues, "issues": issues}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", default="AGENTS.md")
    ap.add_argument("--max-lines", type=int, default=80)
    ap.add_argument("--max-tokens", type=int, default=900)
    args = ap.parse_args()
    res = audit(args.file, args.max_lines, args.max_tokens)
    print(json.dumps(res, indent=2))
    return 0 if res["passed"] else 2


if __name__ == "__main__":
    sys.exit(main())
