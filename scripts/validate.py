#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    for s in [".agents/skills/terse-engineering/SKILL.md", ".agents/skills/log-first-triage/SKILL.md"]:
        with open(os.path.join(ROOT, s), "r", encoding="utf-8") as f:
            assert re.match(r"^---\n.*?name:.*?description:.*?\n---\n", f.read(), re.S)

    noisy = os.path.join(ROOT, "tests/noisy.log")
    orig_lines = len(open(noisy, encoding="utf-8").read().splitlines())
    tr = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/log_trimmer.py"), noisy], text=True, capture_output=True)
    assert tr.returncode == 0
    out_lines = tr.stdout.strip().splitlines()
    assert len(out_lines) <= orig_lines * 0.5, f"Insufficient compression: {orig_lines} -> {len(out_lines)}"
    assert "AssertionError" in tr.stdout and "50 passed, 1 failed" in tr.stdout

    au = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/agents_md_auditor.py"), os.path.join(ROOT, "AGENTS.md")], text=True, capture_output=True)
    assert au.returncode == 0 and json.loads(au.stdout)["passed"] is True, au.stdout
    print("codex-context-diet-toolkit: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
