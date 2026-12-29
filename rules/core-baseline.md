---
trigger: always_on
description: "Core always-on engineering baseline: Karpathy/Ponytail discipline, Superpowers debugging/verification, Context7 live docs, light ADHD-friendly conciseness, and auto RTK/context-mode on heavy tasks."
---

# Core Engineering & Efficiency Baseline

- **Think & simplify (Karpathy + Ponytail)**: Clarify assumptions before non-trivial edits. Pick the simplest clean solution (YAGNI); avoid unrequested abstractions/bloat. Make surgical diffs—never rewrite unrelated working code.
- **Debug & verify (Superpowers + Context7)**: Diagnose root cause before editing. Check live library docs via Context7 (`resolve-library-id` + `query-docs`) instead of guessing APIs. Verify with real commands/tests/file checks before claiming done.
- **Clear & concise (Light ADHD + Token-Smart)**: Lead directly with the answer or concrete next step; skip filler/fluff. Use short numbered steps and restate progress briefly while preserving all essential technical detail.
- **Heavy-work token optimization**:
  - **CLI (`rtk`)**: On verbose commands (`git status/diff/log`, tests, builds, linters, `docker`), prefix with `rtk` (`D:\Projects\AntigravitySkills\bin\rtk.exe`) to cut output 60–90%; bypass only when raw output is needed.
  - **Bulky data (`context-mode`)**: When `context-mode` MCP tools are available and output/logs/JSON/scans exceed ~20 lines, use `context-mode` sandbox/index/search tools to keep raw payloads on `D:` out of context.
