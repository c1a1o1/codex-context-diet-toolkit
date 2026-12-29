#!/usr/bin/env python3
"""Compress noisy CI/test logs by keeping failure hunks, deduplicating frames, and collapsing passing lines."""
import argparse
import re
import sys

KEEP_RE = re.compile(r"\b(?:ERROR|FAIL(?:ED|URE)?|Exception|Traceback|AssertionError|panic:|FATAL|exit code|Summary:|passed|failed)\b", re.I)
PASS_RE = re.compile(r"^(?:\s*(?:ok|PASS|PASSED|\.+|\[PASS\])\b|.*\bPASSED\b)", re.I)


def trim_lines(lines, context=1):
    keep_idx = set()
    for i, ln in enumerate(lines):
        if KEEP_RE.search(ln) and not (PASS_RE.search(ln) and not re.search(r"fail|error|summary|=", ln, re.I)):
            for j in range(max(0, i - context), min(len(lines), i + context + 1)):
                keep_idx.add(j)

    out = []
    seen_stack = {}
    skipped = 0
    for i, ln in enumerate(lines):
        if i in keep_idx or i >= len(lines) - 2:
            if skipped > 0:
                out.append(f"... [{skipped} noisy/passing lines collapsed] ...")
                skipped = 0
            sig = ln.strip()
            if sig.startswith("File ") or sig.startswith("at "):
                seen_stack[sig] = seen_stack.get(sig, 0) + 1
                if seen_stack[sig] > 2:
                    continue
            out.append(ln.rstrip("\n"))
        else:
            skipped += 1
    if skipped > 0:
        out.append(f"... [{skipped} noisy/passing lines collapsed] ...")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", help="Log file (reads stdin if omitted)")
    ap.add_argument("--context", type=int, default=1)
    args = ap.parse_args()
    if args.file:
        with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
            raw_lines = f.readlines()
    else:
        raw_lines = sys.stdin.readlines()

    trimmed = trim_lines(raw_lines, args.context)
    print("\n".join(trimmed))
    sys.stderr.write(f"[log_trimmer] {len(raw_lines)} -> {len(trimmed)} lines\n")


if __name__ == "__main__":
    main()
