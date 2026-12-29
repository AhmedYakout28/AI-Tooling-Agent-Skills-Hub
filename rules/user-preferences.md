---
trigger: always_on
description: "User profile & machine preferences: plain presentation-style Egyptian Arabic explanations, strict D:\Projects\ storage (zero downloads on C:), Windows PowerShell 5.1, primary web/RTL stack, and quota/zero-billing discipline."
---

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
