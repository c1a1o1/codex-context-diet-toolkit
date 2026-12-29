# AGENTS.md

- Read target files before editing. Keep diffs minimal and scoped.
- Run `python3 scripts/validate.py` after edits; report exact exit code.
- Pipe verbose build/test logs through `python3 scripts/log_trimmer.py` before analyzing.
- Never commit secrets, `.env`, or generated artifacts.
- Put specialized playbooks in `.agents/skills/*/SKILL.md` to keep this file lean.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-context-diet-toolkit)*
