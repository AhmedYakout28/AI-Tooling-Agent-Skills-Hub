import os
import re
import shutil
import sys
from pathlib import Path

LIB_BASE = Path(r"D:\Projects\AI-Library")
GLOBAL_SKILLS = Path(r"D:\Projects\AntigravitySkills\skills")
SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv", "__pycache__",
    "tests", "test", "evals", "fixtures", "dist", "build", "target",
}

SPECS = [
    # --- 16 from AI-Library/skills ---
    ("skills", "elephant-goldfish-model", "elephant-goldfish-model",
     "Google's Elephant-Goldfish spec-driven workflow: context-rich Elephant drafts specs while memoryless Goldfish subagents blind-review for gaps and assumptions."),
    ("skills", "claude-seo", "claude-seo",
     "Comprehensive technical SEO and GEO (Generative Engine Optimization) audit suite covering schema, E-E-A-T, llms.txt, local SEO, and AI search readiness."),
    ("skills", "claude-ads", "claude-ads",
     "Paid-media operations and audit skills for Google, Meta, YouTube, LinkedIn, and TikTok ad campaigns with structured reporting."),
    ("skills", "geo-seo-claude", "geo-seo-claude",
     "Generative Engine Optimization (GEO) skills to improve citability and visibility across ChatGPT, Perplexity, Gemini, and AI Overviews."),
    ("skills", "knowledge-work-plugins", "knowledge-work-plugins",
     "Official Anthropic knowledge-work plugins and role-specific skills covering office workflows, research, docs, operations, and analysis."),
    ("skills", "bughunter", "bughunter",
     "Agentic bug-bounty and vulnerability assessment skills covering recon, OWASP checks, API auditing, and security reporting."),
    ("skills", "agency-agents", "agency-agents",
     "The Agency: 50+ specialized AI agent personas with domain-specific workflows, tones, and structured deliverables."),
    ("skills", "awesome-claude-code-subagents", "awesome-claude-code-subagents",
     "Curated directory of 100+ specialized Claude Code subagents organized by engineering, design, QA, security, and product roles."),
    ("skills", "hallmark", "hallmark",
     "Together AI's anti-AI-slop design-taste skill with curated themes, real photography guidance, and UI polish rules."),
    ("skills", "unslop", "unslop",
     "Audits and fixes generic AI-looking UIs by stripping purple gradients, cliché glows, emoji labels, and uneven spacing."),
    ("skills", "claude-code-templates", "claude-code-templates",
     "Large registry of 900+ reusable agent skills, commands, hooks, and workflow templates for coding agents."),
    ("skills", "awesome-claude-code", "awesome-claude-code",
     "Curated awesome-list directory of top Claude Code tools, slash commands, MCP servers, hooks, and workflow resources."),
    ("skills", "logo-design-claude-skills", "logo-design-claude-skills",
     "Full brand and website lifecycle skills including logo design, typography, accessibility audits, and creative assets."),
    ("skills", "brag", "brag",
     "Turns a project or website codebase into a short shareable launch video with motion, music, and social copy."),
    ("skills", "claude-jarvis", "claude-jarvis",
     "Universal intent router skill that automatically picks and runs the best matching skill across installed packs."),
    ("skills", "ai-agents-community", "ai-agents-community",
     "Community AI agents resource collection (m7mdknight/ai-agents-community) with practical agent guides and setups."),

    # --- 15 from AI-Library/mcp-and-tools ---
    ("mcp-and-tools", "context7", "context7-source",
     "Local Context7 MCP source and skills for up-to-date, version-specific library documentation lookup."),
    ("mcp-and-tools", "chrome-devtools-mcp", "chrome-devtools-source",
     "Local Chrome DevTools MCP server source and debugging skills for live browser inspection, performance, and a11y."),
    ("mcp-and-tools", "playwright-mcp", "playwright-mcp",
     "Official Microsoft Playwright MCP server reference for structured accessibility-tree browser automation."),
    ("mcp-and-tools", "browser-use", "browser-use",
     "Browser-use framework and skills enabling AI agents to browse real websites and execute interactive web tasks."),
    ("mcp-and-tools", "agent-browser", "agent-browser",
     "Vercel Labs agent-browser CLI and skills for fast, reliable automated web navigation by coding agents."),
    ("mcp-and-tools", "composio", "composio",
     "Composio toolkit reference and skills for connecting AI agents to 1000+ external apps and OAuth integrations."),
    ("mcp-and-tools", "n8n-mcp", "n8n-mcp",
     "n8n MCP server and workflow skills to build, validate, test, and debug n8n automations via AI agents."),
    ("mcp-and-tools", "21st-magic-mcp", "21st-magic-mcp",
     "21st.dev component catalog MCP skills for searching and installing React/Tailwind UI components, logos, and themes."),
    ("mcp-and-tools", "astryx", "astryx",
     "Meta's open-source React 19 + StyleX design system (Astryx) skill with CLI and MCP component/token specs."),
    ("mcp-and-tools", "uiverse-galaxy", "uiverse-galaxy",
     "Open-source library of HTML/CSS UI components (buttons, cards, loaders, toggles) from Uiverse Galaxy."),
    ("mcp-and-tools", "claude-task-master", "claude-task-master",
     "Task Master reference for breaking large PRDs into dependency-ordered coding tasks for AI agents."),
    ("mcp-and-tools", "llm-council", "llm-council",
     "Andrej Karpathy's LLM Council: multi-model deliberation where models answer, peer-review anonymously, and synthesize a verdict."),
    ("mcp-and-tools", "free-claude-code", "free-claude-code",
     "Local reverse-proxy guide to route Claude Code CLI requests to free-tier or alternative LLM providers."),
    ("mcp-and-tools", "remotion", "remotion",
     "Remotion framework reference and skills for creating programmatic videos and motion graphics in React."),
    ("mcp-and-tools", "chatterbox", "chatterbox",
     "Resemble AI Chatterbox open-source TTS and voice-cloning library reference for local speech generation."),
]


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    fm_raw, body = m.group(1), m.group(2)
    name, desc = "", ""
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
                while i < len(lines) and (lines[i].startswith("  ") or lines[i].startswith("\t") or lines[i].strip() == ""):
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
    return '"' + clean.replace("\\", "\\\\").replace('"', '\\"') + '"'


def find_subskills(repo_dir: Path):
    items = []
    seen = set()
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        if "SKILL.md" in files:
            fp = Path(root) / "SKILL.md"
            try:
                if fp.stat().st_size < 100:
                    continue
            except OSError:
                continue
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            fm, body = parse_frontmatter(txt)
            nm = (fm.get("name") or fp.parent.name).strip() or fp.parent.name
            key = nm.lower()
            if key in seen:
                continue
            seen.add(key)
            ds = " ".join((fm.get("description") or "").split())
            if not ds:
                for line in body.splitlines():
                    st = line.strip()
                    if st and not st.startswith("#") and not st.startswith("```") and not st.startswith("<"):
                        ds = st[:160]
                        break
            items.append({
                "name": nm,
                "desc": ds,
                "rel": fp.relative_to(repo_dir).as_posix(),
                "abs": str(fp),
                "size": fp.stat().st_size,
                "body": body,
            })
    return sorted(items, key=lambda x: x["rel"].lower())


def read_readme(repo_dir: Path, max_chars: int = 3500) -> str:
    for fn in ("README.md", "CLAUDE.md", "AGENTS.md"):
        p = repo_dir / fn
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            lines = [
                ln for ln in txt.splitlines()
                if not ln.strip().startswith(("<p align", "</p>", "<img", "[!["))
            ]
            out = "\n".join(lines).strip()
            if len(out) > max_chars:
                out = out[:max_chars].rsplit("\n", 1)[0] + "\n\n*(See full README in source repository.)*"
            return out
    return ""


def write_skill(skill_name: str, repo_dir: Path, desc: str):
    items = find_subskills(repo_dir)
    sdir = GLOBAL_SKILLS / skill_name
    if sdir.exists():
        shutil.rmtree(sdir)
    sdir.mkdir(parents=True, exist_ok=True)
    header = f"---\nname: {skill_name}\ndescription: {yaml_quote(desc)}\n---\n\n"
    refs = {}

    if len(items) == 1 and items[0]["size"] <= 18000:
        body = (
            items[0]["body"].strip()
            + f"\n\n---\n\n## Source Repository\n- Local repo: `{repo_dir}`\n- Original skill file: `{items[0]['abs']}`\n"
        )
    elif len(items) == 0:
        readme = read_readme(repo_dir, max_chars=7500)
        body = (
            f"# {skill_name}\n\n{desc}\n\n"
            f"## Local Repository\n- Path: `{repo_dir}`\n\n"
            f"## Overview\n\n{readme}\n"
        )
    elif len(items) <= 26:
        rows = [f"- **`{it['name']}`**: {it['desc'][:160]}\n  - Path: `{it['abs']}`" for it in items]
        readme = read_readme(repo_dir, max_chars=2000)
        body = (
            f"# {skill_name}\n\n{desc}\n\n"
            f"## How to Use\n1. Local repository: `{repo_dir}`\n"
            f"2. Read the matching sub-skill `SKILL.md` file below before executing.\n\n"
            f"## Available Sub-Skills ({len(items)})\n\n" + "\n".join(rows)
            + (f"\n\n## Overview\n\n{readme}" if readme else "")
        )
    else:
        top = items[:20]
        rows = [f"- **`{it['name']}`**: {it['desc'][:140]} (`{it['abs']}`)" for it in top]
        readme = read_readme(repo_dir, max_chars=1800)
        body = (
            f"# {skill_name}\n\n{desc}\n\n"
            f"## How to Use\n1. Local repository: `{repo_dir}`\n"
            f"2. Read [references/catalog.md](./references/catalog.md) to browse all **{len(items)}** sub-skills, then read the specific `SKILL.md` path before executing.\n\n"
            f"## Key Sub-Skills (20 of {len(items)})\n\n" + "\n".join(rows)
            + (f"\n\n## Overview\n\n{readme}" if readme else "")
        )
        cat_lines = [f"# {skill_name} — Full Catalog ({len(items)} sub-skills)\n", f"Source: `{repo_dir}`\n"]
        for it in items:
            cat_lines.append(f"- **`{it['name']}`** (`{it['rel']}`): {it['desc'][:180]}\n  - Full path: `{it['abs']}`")
        refs["catalog.md"] = "\n".join(cat_lines) + "\n"

    full = header + body.strip() + "\n"
    if len(full.encode("utf-8")) > 22000:
        full = full.encode("utf-8")[:22000].decode("utf-8", errors="ignore").rsplit("\n", 1)[0] + "\n"
    (sdir / "SKILL.md").write_text(full, encoding="utf-8")
    if refs:
        rdir = sdir / "references"
        rdir.mkdir(parents=True, exist_ok=True)
        for rn, rc in refs.items():
            (rdir / rn).write_text(rc, encoding="utf-8")
    print(f"[BUILT] {skill_name:<30} subskills={len(items):<4} bytes={len(full.encode('utf-8'))}")


def main():
    for cat, folder, skill_name, desc in SPECS:
        repo_dir = LIB_BASE / cat / folder
        if not repo_dir.exists():
            print(f"[MISSING] {repo_dir}")
            continue
        write_skill(skill_name, repo_dir, desc)

    # Validate all global skills
    dirs = sorted(d for d in GLOBAL_SKILLS.iterdir() if d.is_dir())
    total_fm = 0
    bad = []
    for d in dirs:
        sm = d / "SKILL.md"
        if not sm.exists():
            bad.append(f"{d.name}: missing SKILL.md")
            continue
        raw = sm.read_text(encoding="utf-8")
        if len(raw.encode("utf-8")) >= 24000:
            bad.append(f"{d.name}: >= 24KB")
        fm, _ = parse_frontmatter(raw)
        if not fm.get("name") or not fm.get("description"):
            bad.append(f"{d.name}: bad frontmatter")
        total_fm += len(fm.get("name", "")) + len(fm.get("description", ""))
    print(f"\nTOTAL GLOBAL SKILLS: {len(dirs)} | frontmatter ~{total_fm/4:.0f} tokens est. (budget 20,000) | errors={len(bad)}")
    for b in bad:
        print("  ERR:", b)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
