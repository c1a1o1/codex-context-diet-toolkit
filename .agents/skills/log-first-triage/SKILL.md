---
name: log-first-triage
description: Diagnose failing tests and CI runs from trimmed failure hunks instead of flooding context with raw logs.
---

# Log-First Triage

1. Pipe raw output through `python3 scripts/log_trimmer.py <logfile>`.
2. Isolate the first root exception or assertion—ignore cascading downstream failures.
3. Reproduce that single test case locally, fix minimally, then re-run the suite.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-context-diet-toolkit)*
