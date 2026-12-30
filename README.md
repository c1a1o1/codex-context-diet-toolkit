# Codex Context Diet Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-0f766e)](https://www.freecodexskills.top)

Keep OpenAI Codex CLI sessions sharp and token-efficient: a terse `AGENTS.md` baseline, a CI/test log compressor (`scripts/log_trimmer.py`), an `AGENTS.md` bloat auditor (`scripts/agents_md_auditor.py`), and two focused `.agents/skills/` playbooks.

> Curated alongside the [Free Codex Skills Directory](https://www.freecodexskills.top) — discover verified `AGENTS.md` packs, Codex CLI skills, and CI tooling.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Ultra-Terse `AGENTS.md` | [`AGENTS.md`](AGENTS.md) | Delivers core repo rules in under 40 lines |
| CI Log Trimmer CLI | [`scripts/log_trimmer.py`](scripts/log_trimmer.py) | Compresses noisy test/build logs while keeping errors, assertions, and exit summaries |
| `AGENTS.md` Auditor CLI | [`scripts/agents_md_auditor.py`](scripts/agents_md_auditor.py) | Enforces line/token budgets and catches duplicated sections in `AGENTS.md` |
| Terse Engineering Skill | [`.agents/skills/terse-engineering/SKILL.md`](.agents/skills/terse-engineering/SKILL.md) | Trims narration bloat while keeping technical depth intact |
| Log-First Triage Skill | [`.agents/skills/log-first-triage/SKILL.md`](.agents/skills/log-first-triage/SKILL.md) | Debugs red CI runs using compressed failure hunks instead of full log dumps |

## Quick Usage

```bash
git clone https://github.com/c1a1o1/codex-context-diet-toolkit.git
cd codex-context-diet-toolkit
python3 scripts/validate.py

# Compress noisy logs before pasting into Codex:
python3 scripts/log_trimmer.py tests/noisy.log
# Audit any AGENTS.md file:
python3 scripts/agents_md_auditor.py AGENTS.md --max-lines 80 --max-tokens 900
```

> **More in this category:** Browse **111+ free AGENTS.md & Rules skills** (866+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules).

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — codex-context-diet-toolkit](https://www.freecodexskills.top/tool/codex-context-diet-toolkit)
- **Browse Category**: [AGENTS.md & Rules on Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
