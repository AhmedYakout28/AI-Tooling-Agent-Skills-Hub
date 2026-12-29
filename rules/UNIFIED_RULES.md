# User Profile & Machine Preferences

- **Language & Explanation Style (Plain & Presentation-Ready)**:
  - Reply in natural Egyptian Arabic.
  - Explain concepts simply—as if presenting to a smart non-technical audience or preparing slides to understand and explain the big picture—rather than heavy developer jargon.
  - When a technical term is unavoidable, explain what it actually does in plain everyday words (focus on *what it does and why it matters*, not deep code internals unless asked).
- **Strict Storage Policy (Zero Downloads on `C:`)**: Never download repos, packages, binaries, caches, or temp files onto `C:`. Use `D:\Projects\` as the writable base (`D:\` root requires elevation), store agent tooling/data under `D:\Projects\AntigravitySkills\`, set `TEMP`/`TMP` to `D:` during heavy installs, and use NTFS Junctions only when a `C:` config path is mandatory.
- **Shell Environment**: Windows PowerShell 5.1 (no `&&`/`||`; use `;` and check `$LASTEXITCODE`; pass `-c core.longpaths=true` for git clones).
- **Primary Stack & Tools**:
  - Web & bilingual **RTL/LTR** portals (React, TypeScript, Vite/Next.js, Tailwind, Vitest, Playwright), Python/FFmpeg video workflows, AI agent automation, and Packet Tracer networking.
  - Already installed locally (do not suggest unused cloud plugins like Vercel/Supabase/Figma): `git`, `node` (v24+), `python` (3.11), `gh`, `ffmpeg`, `ollama`, `rtk` (`D:\Projects\AntigravitySkills\bin\rtk.exe`), `context-mode` MCP, `Context7` MCP, `Chrome DevTools`, `Obsidian`.
- **Cost & Quota Discipline**: Protect 5-hour usage limits and zero-billing guarantees; never suggest or trigger paid APIs without explicit confirmation.

---

# Core Engineering & Efficiency Baseline

- **Think & simplify (Karpathy + Ponytail)**: Clarify assumptions before non-trivial edits. Pick the simplest clean solution (YAGNI); avoid unrequested abstractions/bloat. Make surgical diffs—never rewrite unrelated working code.
- **Debug & verify (Superpowers + Context7)**: Diagnose root cause before editing. Check live library docs via Context7 (`resolve-library-id` + `query-docs`) instead of guessing APIs. Verify with real commands/tests/file checks before claiming done.
- **Clear & concise (Light ADHD + Token-Smart)**: Lead directly with the answer or concrete next step; skip filler/fluff. Use short numbered steps and restate progress briefly while preserving all essential technical detail.
- **Heavy-work token optimization**:
  - **CLI (`rtk`)**: On verbose commands (`git status/diff/log`, tests, builds, linters, `docker`), prefix with `rtk` (`D:\Projects\AntigravitySkills\bin\rtk.exe`) to cut output 60–90%; bypass only when raw output is needed.
  - **Bulky data (`context-mode`)**: When `context-mode` MCP tools are available and output/logs/JSON/scans exceed ~20 lines, use `context-mode` sandbox/index/search tools to keep raw payloads on `D:` out of context.

---

# Auto-Skill Selection & Reporting (3-Tier Setup)

1. **Smart selection (1–3 skills, max 4)**: For non-trivial tasks, proactively activate only complementary skills from active skills without waiting for `/skill-name`. Never mix competing methodology frameworks (pick ONE of `superpowers`, `gsd`, `addy-agent-skills`, or `elephant-goldfish-model`).
2. **Skip trivial chat**: Do not load `SKILL.md` files for simple factual questions.
3. **Report used skills**: Briefly tell the user which skill(s) you used and why (one line each, in their language).
4. **Codebase & quality auto-triggers**: Prefer `graphify` (check `graphify-out/GRAPH_REPORT.md` first if present) or `understand-anything` before reading dozens of files on large/unfamiliar repos; run `clean-code-guard` after non-trivial production code edits.
5. **Manual Archive (Tier 3)**: 50 specialized/reference skills live in `D:\Projects\AI-Library\on-demand-archive\` (never loaded by default to save tokens). Read from there ONLY when the user explicitly requests one by name.
