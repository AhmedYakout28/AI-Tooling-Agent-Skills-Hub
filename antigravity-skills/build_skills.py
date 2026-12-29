import os
import re
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(r"D:\Projects\AntigravitySkills")
REPOS_DIR = BASE_DIR / "repos"
SKILLS_DIR = BASE_DIR / "skills"

SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__",
    "tests", "test", "evals", "fixtures", "dist", "build", "target",
}

# Curated crisp descriptions (<= 240 chars each) so Antigravity's 20k aggregate budget stays lean (~3k tokens)
SKILL_SPECS = [
    ("superpowers", "superpowers", "bundle",
     "Structured software engineering workflow enforcing brainstorming, planning, TDD, debugging, git worktrees, and subagent verification before coding."),
    ("matt-pocock-skills", "matt-pocock-skills", "bundle",
     "Matt Pocock's practical engineering workflows: grill-me spec interviews, write-a-plan, TDD, edit-article, and codebase retro skills."),
    ("ecc", "ecc", "bundle",
     "Everything Claude Code (ECC): comprehensive agent harness with security, TDD, architecture, language patterns, verification, and memory skills."),
    ("karpathy-skills", "karpathy-skills", "single",
     "Andrej Karpathy-inspired coding guardrails: think before coding, simplicity first, surgical minimal diffs, and goal-driven verification."),
    ("anthropic-skills", "anthropic-skills", "bundle",
     "Official Anthropic Agent Skills catalog for docx/xlsx/pptx/pdf creation, frontend design, MCP building, skill creation, and web testing."),
    ("ponytail", "ponytail", "bundle",
     "Lazy senior developer YAGNI workflow: prevents over-engineering, reviews diffs for bloat, audits repos for dead code, and tracks tech debt."),
    ("agent-reach", "agent-reach", "single",
     "Zero-API-fee social and web search CLI instructions for reading X/Twitter, Reddit, YouTube, GitHub, RSS, and web pages."),
    ("graphify", "graphify", "single_large",
     "Builds a queryable knowledge graph from codebases, docs, SQL, and media via tree-sitter AST to cut tokens and map architecture."),
    ("rea", "rea", "bundle",
     "Reverse Engineer Anything (REA): inspect apps, binaries, games, and websites down to internals to explain features and rebuild them."),
    ("last30days", "last30days", "single_large",
     "Researches the last 30 days of real discussions and trends across Reddit, X, YouTube, Hacker News, and web sources ranked by engagement."),
    ("understand-anything", "understand-anything", "bundle",
     "Maps unfamiliar codebases into interactive layered knowledge graphs, dependency tours, and plain-English architecture explanations."),
    ("career-ops", "career-ops", "single_large",
     "AI job search and career pipeline: evaluates job descriptions, scores fit against a CV, tailors ATS-friendly resumes, and tracks applications."),
    ("gstack", "gstack", "bundle",
     "Garry Tan's role-based engineering suite: CEO/engineering plan reviews, QA, code review, security checks, and shipping workflows."),
    ("caveman", "caveman", "bundle",
     "Ultra-terse token-saving communication mode and prompt/memory compression skills that strip filler while preserving technical accuracy."),
    ("claude-mem", "claude-mem", "bundle",
     "Persistent cross-session memory system for coding agents: captures observations, compresses context, and searches past project decisions."),
    ("headroom", "headroom", "single",
     "Token-reduction proxy and context optimizer that compresses large logs, JSON payloads, tool outputs, and RAG chunks before LLM calls."),
    ("gsd", "gsd-core", "bundle",
     "Get Shit Done (GSD Core): spec-driven multi-phase project execution, milestone auditing, planning, debugging, and verification workflows."),
    ("bmad-method", "bmad-method", "bundle",
     "Breakthrough Method for Agile AI-Driven Development: coordinates PM, Architect, Dev, QA, and brainstorming personas end-to-end."),
    ("ui-ux-pro-max", "ui-ux-pro-max", "bundle",
     "Design intelligence for web and mobile UI/UX: curated palettes, typography pairings, design systems, banners, and slides without AI slop."),
    ("taste-skill", "taste-skill", "single_large",
     "Opinionated frontend design-taste skill enforcing refined layouts, typography, spatial rhythm, and visual craft over generic templates."),
    ("diagram-design", "diagram-design", "single_large",
     "Generates crisp, editorial self-contained HTML + SVG diagrams across 54 diagram types matching brand palettes with zero Mermaid slop."),
    ("open-montage", "open-montage", "bundle",
     "Agentic video production studio pipeline: script, storyboard, asset generation, composition, TTS, and rendering workflows."),
    ("hyperframes", "hyperframes", "bundle",
     "HTML/CSS/GSAP programmatic video composition and frame-accurate MP4 rendering skills by HeyGen for launches, promos, and motion graphics."),
    ("humanizer", "humanizer", "single_large",
     "Removes AI writing clichés, filler phrases, and robotic cadence from prose and docs based on Wikipedia's Signs of AI Writing."),
    ("i-have-adhd", "i-have-adhd", "single",
     "ADHD-friendly output formatting: leads with the first concrete action, uses short numbered steps, restates state, and avoids tangents."),
    ("marketing-skills", "marketing-skills", "bundle",
     "Comprehensive growth engineering & marketing playbook: CRO, copywriting, SEO/AI-SEO, pricing, launches, ads, and analytics."),
    ("playwright-skill", "playwright-skill", "playwright_combo",
     "Playwright browser automation and CLI workflows for E2E testing, screenshots, element inspection, tracing, and UI verification."),
    ("archify", "archify", "bundle",
     "Turns codebases, plans, and PRs into architecture diagnoses, interactive diagrams, codebase simplifications, and walkthroughs."),
    ("impeccable", "impeccable", "bundle",
     "Frontend design-director toolkit by Paul Bakaus for auditing, critiquing, polishing, animating, and elevating web UI fidelity."),
    ("ppt-master", "ppt-master", "single",
     "Generates natively editable PowerPoint (.pptx) presentations from documents or ideas with clean layouts, SVG charts, and speaker notes."),
    ("omniroute", "omniroute", "bundle",
     "Local multi-provider AI gateway skills: routing, quota fallback, model aliasing, token compression, and OpenAI-compatible endpoints."),
    ("rtk", "rtk", "tool_readme",
     "RTK (Rust Token Killer): CLI proxy that intercepts and compresses verbose git, test, build, and Docker outputs by 60-90% to save tokens."),
    ("free-llm-api", "awesome-free-llm-apis", "free_llm_combo",
     "Directory of legitimate free-tier LLM APIs (Gemini, Groq, OpenRouter, NVIDIA NIM, Mistral) with endpoints, limits, and model lists."),
    ("lemo-opuscar", "lemo-opuscar", "bundle",
     "Code-driven mini-film studio with 99 programmatic visual/animation styles using HTML5 Canvas/WebGL, audio, and FFmpeg without video models."),
    ("nvidia-skillspector", "nvidia-skillspector", "single_nonfixture",
     "NVIDIA SkillSpector security scanner for auditing third-party agent skills for prompt injection, exfiltration, and supply-chain risks."),
    ("nvidia-skills", "nvidia-skills", "bundle",
     "Official NVIDIA agent skills and plugins for CUDA, NeMo, Physical AI, Cosmos Data Factory, robotics, simulation, and RAG pipelines."),
    ("firecrawl", "firecrawl", "bundle",
     "Firecrawl web-data skills for live web search, scraping, crawling, structured extraction, and browser automation via Firecrawl CLI/API."),
    ("awesome-design-md", "awesome-design-md", "tool_readme",
     "Curated library of 134 DESIGN.md brand design-system files (Apple, Linear, Vercel, Stripe, etc.) to drop into projects for consistent AI UI design."),
    ("ffmpeg-skill", "ffmpeg-skill", "single",
     "Local FFmpeg video and audio editor skill: cut, join, reframe, captions, overlays, silence removal, loudness, and platform exports with Python stdlib."),
    ("blender-skills", "blender-skills", "bundle",
     "95+ specialized Blender 3D skills for modeling, animation, shading, archviz, lighting, optimization, and Blender MCP workflows."),
    ("plannotator", "plannotator", "bundle",
     "Interactive human-in-the-loop review workspace to visually annotate AI execution plans, specs, artifacts, and code diffs before/after execution."),
    ("context-mode", "context-mode", "tool_readme",
     "Local MCP context-optimization plugin that sandboxes bulky tool outputs and indexes them with SQLite FTS5 to cut context token usage by up to 98%."),
    ("cli-anything", "cli-anything", "bundle",
     "Makes GUI software agent-native by providing 150+ structured CLI harnesses (Blender, Audacity, QGIS, Calibre, Browser) with JSON outputs."),
    ("orca", "orca", "bundle",
     "Multi-agent desktop orchestrator and companion skills (orca-cli, computer-use, Android emulator, Jira/Linear) to run and supervise coding agents."),
    ("t3-code", "t3-code", "tool_readme",
     "Open-source unified web/desktop/mobile control plane by ping.gg to launch, monitor, and approve coding agent threads from any device."),
    ("vercel-agent-skills", "vercel-agent-skills", "bundle",
     "Official Vercel agent skills: React/Next.js best practices, composition patterns, React Native, view transitions, web design, and Vercel deployment."),
    ("cloudflare-security-audit", "cloudflare-security-audit", "single_large",
     "Cloudflare security audit skill for running thorough multi-phase application, auth, API, and infrastructure security assessments."),
    ("addy-agent-skills", "addy-agent-skills", "bundle",
     "Addy Osmani's Google-inspired SDLC engineering skills: spec-driven, doubt-driven, interview-me, incremental build, verification, code review, and shipping."),
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    fm_raw, body = m.group(1), m.group(2)
    name = ""
    desc = ""
    lines = fm_raw.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("name:"):
            name = ln.split(":", 1)[1].strip().strip("\"'")
        elif ln.startswith("description:"):
            val = ln.split(":", 1)[1].strip()
            if val in (">", ">-", "|", "|-", ""):
                buf = []
                i += 1
                while i < len(lines) and (
                    lines[i].startswith("  ")
                    or lines[i].startswith("\t")
                    or lines[i].strip() == ""
                ):
                    buf.append(lines[i].strip())
                    i += 1
                desc = " ".join(x for x in buf if x)
                continue
            else:
                desc = val.strip("\"'")
        i += 1
    return {"name": name, "description": desc}, body


def yaml_quote(s: str) -> str:
    clean = " ".join(s.replace("\r", " ").replace("\n", " ").split())
    clean = clean.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{clean}"'


def make_frontmatter(name: str, desc: str) -> str:
    return f"---\nname: {name}\ndescription: {yaml_quote(desc)}\n---\n\n"


def path_priority(rel_posix: str) -> tuple[int, int, str]:
    low = rel_posix.lower()
    if low.startswith("skills/"):
        p = 0
    elif low.startswith(".agents/skills/") or low.startswith(".agent/skills/"):
        p = 1
    elif low.startswith("plugins/") or "plugin" in low:
        p = 2
    elif low.startswith(".claude/skills/"):
        p = 3
    elif low.startswith(".cursor/skills/"):
        p = 4
    else:
        p = 5
    return (p, len(rel_posix), rel_posix)


def find_skills_in_repo(repo_dir: Path) -> list[dict]:
    raw = []
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        if "SKILL.md" in files:
            fp = Path(root) / "SKILL.md"
            try:
                sz = fp.stat().st_size
            except OSError:
                continue
            if sz < 100:
                continue  # skip symlink/stub pointers
            rel = fp.relative_to(repo_dir).as_posix()
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            fm, body = parse_frontmatter(txt)
            sub_name = (fm.get("name") or fp.parent.name).strip()
            if not sub_name:
                sub_name = fp.parent.name
            sub_desc = " ".join((fm.get("description") or "").split())
            if not sub_desc:
                # extract first non-heading non-empty line from body
                for line in body.splitlines():
                    st = line.strip()
                    if st and not st.startswith("#") and not st.startswith("```") and not st.startswith("<"):
                        sub_desc = st[:180]
                        break
            raw.append({
                "name": sub_name,
                "desc": sub_desc,
                "rel": rel,
                "abs": str(fp),
                "size": sz,
                "prio": path_priority(rel),
                "body": body,
            })

    # Deduplicate by normalized sub-skill name, keeping highest-priority path
    by_key: dict[str, dict] = {}
    for item in sorted(raw, key=lambda x: x["prio"]):
        key = item["name"].lower()
        if key not in by_key:
            by_key[key] = item
    return sorted(by_key.values(), key=lambda x: x["rel"].lower())


def read_readme_highlights(repo_dir: Path, max_chars: int = 4500) -> str:
    for fname in ("README.md", "CLAUDE.md", "AGENTS.md"):
        p = repo_dir / fname
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            # strip HTML tags/images cleanly without losing commands/headings
            lines = []
            for ln in txt.splitlines():
                st = ln.strip()
                if st.startswith("<p align") or st.startswith("</p>") or st.startswith("<img") or st.startswith("[!["):
                    continue
                lines.append(ln)
            cleaned = "\n".join(lines).strip()
            if len(cleaned) > max_chars:
                cleaned = cleaned[:max_chars].rsplit("\n", 1)[0] + "\n\n*(Truncated — see full README in source repository.)*"
            return cleaned
    return ""


def write_skill_file(skill_name: str, desc: str, body: str, extra_refs: dict[str, str] | None = None) -> Path:
    sdir = SKILLS_DIR / skill_name
    if sdir.exists():
        shutil.rmtree(sdir)
    sdir.mkdir(parents=True, exist_ok=True)
    content = make_frontmatter(skill_name, desc) + body.strip() + "\n"
    out = sdir / "SKILL.md"
    out.write_text(content, encoding="utf-8")
    if extra_refs:
        rdir = sdir / "references"
        rdir.mkdir(parents=True, exist_ok=True)
        for ref_name, ref_content in extra_refs.items():
            (rdir / ref_name).write_text(ref_content, encoding="utf-8")
    return out


def build_single(skill_name: str, repo_dir: Path, desc: str, large: bool = False):
    items = find_skills_in_repo(repo_dir)
    if not items:
        build_tool_readme(skill_name, repo_dir, desc)
        return
    # Prefer the largest / main skill if multiple mirrors existed
    main = max(items, key=lambda x: x["size"])
    body = main["body"].strip()
    footer = (
        f"\n\n---\n\n## Source Repository\n\n"
        f"- Local repository: `{repo_dir}`\n"
        f"- Original skill file: `{main['abs']}`\n"
        f"- Supporting scripts, templates, or references (if any) live alongside `{main['abs']}` inside `{repo_dir}`.\n"
    )
    if not large and len((body + footer).encode("utf-8")) <= 21000 and len((body + footer).splitlines()) <= 700:
        write_skill_file(skill_name, desc, body + footer)
        return

    # Large single skill: put full original body in references/full-instructions.md
    # and keep SKILL.md concise (< 16 KB, < 450 lines) with headings + core sections
    lines = body.splitlines()
    # Extract headings outline + first ~220 lines cleanly at a line boundary
    headings = [ln for ln in lines if ln.startswith("#")]
    preview_lines = lines[:220]
    # Balance unclosed fenced code block if cut inside one
    if sum(1 for ln in preview_lines if ln.strip().startswith("```")) % 2 == 1:
        preview_lines.append("```")
    preview = "\n".join(preview_lines).strip()
    if len(preview.encode("utf-8")) > 14000:
        preview = preview.encode("utf-8")[:14000].decode("utf-8", errors="ignore").rsplit("\n", 1)[0]
        if sum(1 for ln in preview.splitlines() if ln.strip().startswith("```")) % 2 == 1:
            preview += "\n```"

    outline = "\n".join(f"- {h}" for h in headings[:30])
    concise_body = (
        f"# {skill_name}\n\n"
        f"{desc}\n\n"
        f"> **Full Instructions**: This skill's complete specification is stored in "
        f"[references/full-instructions.md](./references/full-instructions.md) "
        f"(and in `{main['abs']}`). Read it before executing complex workflows.\n\n"
        f"## Source & Resources\n\n"
        f"- Local repository: `{repo_dir}`\n"
        f"- Original skill file: `{main['abs']}`\n\n"
        f"## Sections in Full Instructions\n\n{outline}\n\n"
        f"## Core Instructions Preview\n\n{preview}\n"
    )
    write_skill_file(
        skill_name,
        desc,
        concise_body,
        extra_refs={"full-instructions.md": body + footer},
    )


def build_bundle(skill_name: str, repo_dir: Path, desc: str):
    items = find_skills_in_repo(repo_dir)
    if len(items) == 1 and items[0]["size"] <= 20000:
        build_single(skill_name, repo_dir, desc, large=False)
        return

    # Also check commands/*.md if repo uses slash commands heavily (e.g. gsd, ecc)
    cmds = []
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        if Path(root).name == "commands":
            for f in sorted(files):
                if f.endswith(".md"):
                    fp = Path(root) / f
                    cmds.append((f[:-3], str(fp)))

    header = (
        f"# {skill_name}\n\n"
        f"{desc}\n\n"
        f"## How to Use This Skill Bundle\n\n"
        f"1. Local cloned repository: `{repo_dir}`\n"
        f"2. Identify the sub-skill below that matches the user's task.\n"
        f"3. Read that sub-skill's `SKILL.md` file directly with `read_file` before executing it.\n"
        f"4. Any helper scripts or assets referenced inside a sub-skill resolve relative to that sub-skill's directory in `{repo_dir}`.\n\n"
    )

    if len(items) <= 28:
        rows = ["## Available Sub-Skills\n"]
        for it in items:
            d = it["desc"][:180] if it["desc"] else "See SKILL.md for details."
            rows.append(f"- **`{it['name']}`**: {d}\n  - Path: `{it['abs']}`")
        body = header + "\n".join(rows)
        if cmds and len(body.encode("utf-8")) < 15000:
            body += f"\n\n## Additional Command Prompts ({len(cmds)})\n\n" + "\n".join(
                f"- `{cname}`: `{cpath}`" for cname, cpath in cmds[:20]
            )
        readme_snip = read_readme_highlights(repo_dir, max_chars=2500)
        if readme_snip and len(body.encode("utf-8")) < 15000:
            body += f"\n\n## Repository Overview\n\n{readme_snip}"
        if len(body.encode("utf-8")) > 20000:
            body = body.encode("utf-8")[:20000].decode("utf-8", errors="ignore").rsplit("\n", 1)[0]
        write_skill_file(skill_name, desc, body)
    else:
        # > 28 sub-skills: put top 22 in SKILL.md and full catalog in references/catalog.md
        top = items[:22]
        rows = [
            f"## Key Sub-Skills (22 of {len(items)} — Full Catalog in `references/catalog.md`)\n",
            f"Read [references/catalog.md](./references/catalog.md) to browse all **{len(items)}** sub-skills in this bundle.\n",
        ]
        for it in top:
            d = it["desc"][:150] if it["desc"] else "See SKILL.md."
            rows.append(f"- **`{it['name']}`**: {d} (`{it['abs']}`)")
        readme_snip = read_readme_highlights(repo_dir, max_chars=2200)
        body = header + "\n".join(rows)
        if readme_snip:
            body += f"\n\n## Repository Overview\n\n{readme_snip}"
        if len(body.encode("utf-8")) > 20000:
            body = body.encode("utf-8")[:20000].decode("utf-8", errors="ignore").rsplit("\n", 1)[0]

        cat_lines = [
            f"# {skill_name} — Full Sub-Skill Catalog ({len(items)} skills)\n",
            f"Source repository: `{repo_dir}`\n",
        ]
        for it in items:
            d = it["desc"][:200] if it["desc"] else "See SKILL.md."
            cat_lines.append(f"- **`{it['name']}`** (`{it['rel']}`): {d}\n  - Full path: `{it['abs']}`")
        if cmds:
            cat_lines.append(f"\n## Commands ({len(cmds)})\n")
            for cname, cpath in cmds[:200]:
                cat_lines.append(f"- `{cname}`: `{cpath}`")
        write_skill_file(
            skill_name,
            desc,
            body,
            extra_refs={"catalog.md": "\n".join(cat_lines) + "\n"},
        )


def build_tool_readme(skill_name: str, repo_dir: Path, desc: str):
    readme = read_readme_highlights(repo_dir, max_chars=9000)
    body = (
        f"# {skill_name}\n\n"
        f"{desc}\n\n"
        f"## Local Repository\n\n"
        f"- Path: `{repo_dir}`\n"
        f"- Read `{repo_dir / 'README.md'}` for complete installation and CLI flags.\n\n"
        f"## Documentation Summary\n\n{readme}\n"
    )
    write_skill_file(skill_name, desc, body)


def build_playwright_combo(skill_name: str, desc: str):
    r1 = REPOS_DIR / "playwright-skill"
    r2 = REPOS_DIR / "playwright-cli"
    items1 = find_skills_in_repo(r1)
    items2 = find_skills_in_repo(r2)
    parts = [
        f"# {skill_name}\n\n{desc}\n\n",
        "## Included Repositories\n\n",
        f"1. **Playwright General Skill** (`lackeyjb/playwright-skill`): `{r1}`\n",
        f"2. **Microsoft Playwright CLI** (`microsoft/playwright-cli`): `{r2}`\n\n",
        "## Sub-Skills (Read before executing)\n\n",
    ]
    for it in items1 + items2:
        parts.append(f"- **`{it['name']}`**: {it['desc'][:180]}\n  - Path: `{it['abs']}`\n")
    # Inline key instructions from playwright-skill if small
    if items1:
        parts.append("\n---\n\n## Quick Playwright Automation Workflow\n\n")
        parts.append(items1[0]["body"][:6000])
    body = "".join(parts)
    if len(body.encode("utf-8")) > 20000:
        body = body.encode("utf-8")[:20000].decode("utf-8", errors="ignore").rsplit("\n", 1)[0]
    write_skill_file(skill_name, desc, body)


def build_free_llm_combo(skill_name: str, desc: str):
    r1 = REPOS_DIR / "awesome-free-llm-apis"
    r2 = REPOS_DIR / "free-llm-api-resources"
    items1 = find_skills_in_repo(r1)
    readme1 = read_readme_highlights(r1, max_chars=5000)
    readme2 = read_readme_highlights(r2, max_chars=5000)
    parts = [
        f"# {skill_name}\n\n{desc}\n\n",
        "## Local Data Sources (Read live markdown tables from `D:` when needed)\n\n",
        f"- **Awesome Free LLM APIs** (`mnfst/awesome-free-llm-apis`): `{r1}`\n",
    ]
    if items1:
        parts.append(f"  - Skill file: `{items1[0]['abs']}`\n")
    parts.append(f"- **Free LLM API Resources** (`raullenchai/free-llm-api-resources`): `{r2 / 'README.md'}`\n\n")
    if items1:
        parts.append("## Skill Instructions\n\n" + items1[0]["body"][:4500] + "\n\n")
    parts.append("## Awesome Free LLM APIs Preview\n\n" + readme1[:4500] + "\n")
    body = "".join(parts)
    write_skill_file(
        skill_name,
        desc,
        body,
        extra_refs={"free-llm-api-resources-readme.md": readme2},
    )


def validate_all() -> tuple[bool, list[str]]:
    errors = []
    dirs = sorted(d for d in SKILLS_DIR.iterdir() if d.is_dir())
    if len(dirs) != 48:
        errors.append(f"Expected 48 skill dirs, found {len(dirs)}")

    total_fm_chars = 0
    for d in dirs:
        sm = d / "SKILL.md"
        if not sm.exists():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        raw = sm.read_text(encoding="utf-8")
        sz = len(raw.encode("utf-8"))
        lines = raw.splitlines()
        if sz >= 24000:
            errors.append(f"{d.name}: SKILL.md too large ({sz} bytes >= 24000)")
        if len(lines) >= 800:
            errors.append(f"{d.name}: SKILL.md too many lines ({len(lines)} >= 800)")
        if not raw.startswith("---"):
            errors.append(f"{d.name}: missing YAML frontmatter start")
            continue
        fm, _ = parse_frontmatter(raw)
        if fm.get("name") != d.name:
            errors.append(f"{d.name}: frontmatter name '{fm.get('name')}' != dir '{d.name}'")
        if not fm.get("description"):
            errors.append(f"{d.name}: empty description")
        total_fm_chars += len(fm.get("name", "")) + len(fm.get("description", ""))

    est_tokens = total_fm_chars / 4.0
    print(f"Validated {len(dirs)} skills.")
    print(f"Aggregate frontmatter size: {total_fm_chars} chars (~{est_tokens:.0f} tokens est., limit 20,000).")
    if est_tokens >= 5000:
        errors.append(f"Aggregate frontmatter token estimate {est_tokens:.0f} >= 5000")
    return (len(errors) == 0), errors


def main() -> int:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    for skill_name, repo_folder, mode, desc in SKILL_SPECS:
        repo_dir = REPOS_DIR / repo_folder
        if not repo_dir.exists():
            print(f"[ERR] Missing repo: {repo_dir}")
            return 1
        if mode == "single":
            build_single(skill_name, repo_dir, desc, large=False)
        elif mode == "single_large":
            build_single(skill_name, repo_dir, desc, large=True)
        elif mode == "single_nonfixture":
            build_single(skill_name, repo_dir, desc, large=False)
        elif mode == "bundle":
            build_bundle(skill_name, repo_dir, desc)
        elif mode == "tool_readme":
            build_tool_readme(skill_name, repo_dir, desc)
        elif mode == "playwright_combo":
            build_playwright_combo(skill_name, desc)
        elif mode == "free_llm_combo":
            build_free_llm_combo(skill_name, desc)
        sz = (SKILLS_DIR / skill_name / "SKILL.md").stat().st_size
        print(f"[BUILT] {skill_name:<22} <- {repo_folder:<24} ({sz} bytes)")

    ok, errors = validate_all()
    if not ok:
        print("VALIDATION ERRORS:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"ALL {len(SKILL_SPECS)} SKILLS VALIDATED SUCCESSFULLY.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
