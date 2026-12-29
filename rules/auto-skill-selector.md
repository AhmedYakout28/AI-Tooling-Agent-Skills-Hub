---
trigger: always_on
description: "3-tier skill routing: auto-selects 1-3 core skills from active-skills, reports what was used and why, and locates archived manual skills in on-demand-archive."
---

# Auto-Skill Selection & Reporting (3-Tier Setup)

1. **Smart selection (1–3 skills, max 4)**: For non-trivial tasks, proactively activate only complementary skills from active skills without waiting for `/skill-name`. Never mix competing methodology frameworks (pick ONE of `superpowers`, `gsd`, `addy-agent-skills`, or `elephant-goldfish-model`).
2. **Skip trivial chat**: Do not load `SKILL.md` files for simple factual questions.
3. **Report used skills**: Briefly tell the user which skill(s) you used and why (one line each, in their language).
4. **Codebase & quality auto-triggers**: Prefer `graphify` (check `graphify-out/GRAPH_REPORT.md` first if present) or `understand-anything` before reading dozens of files on large/unfamiliar repos; run `clean-code-guard` after non-trivial production code edits.
5. **Manual Archive (Tier 3)**: 50 specialized/reference skills live in `D:\Projects\AI-Library\on-demand-archive\` (never loaded by default to save tokens). Read from there ONLY when the user explicitly requests one by name.
