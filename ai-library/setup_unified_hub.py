import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

OLD_SKILLS = Path(r"D:\Projects\AntigravitySkills\skills")
OLD_RULES = Path(r"D:\Projects\AntigravitySkills\rules")

HUB = Path(r"D:\Projects\AI-Library")
ACTIVE_DIR = HUB / "active-skills"
ARCHIVE_DIR = HUB / "on-demand-archive"
RULES_DIR = HUB / "rules"

# Tier 2: 29 core curated always-visible On-Demand skills
ACTIVE_SKILLS = [
    # Engineering & Planning (pick ONE workflow per project)
    "superpowers",
    "addy-agent-skills",
    "gsd",
    "elephant-goldfish-model",
    "karpathy-skills",
    "ponytail",
    # Codebase Understanding & Diagrams
    "graphify",
    "understand-anything",
    "archify",
    "diagram-design",
    # UI/UX, Frontend & Browser QA
    "ui-ux-pro-max",
    "taste-skill",
    "hallmark",
    "impeccable",
    "unslop",
    "awesome-design-md",
    "vercel-agent-skills",
    "playwright-skill",
    # Security
    "cloudflare-security-audit",
    # Content, Presentations, Research & Growth
    "humanizer",
    "ppt-master",
    "last30days",
    "agent-reach",
    "marketing-skills",
    "claude-seo",
    "geo-seo-claude",
    # Video, Motion & 3D
    "ffmpeg-skill",
    "hyperframes",
    "blender-skills",
]

START_MARK = "<!-- UNIFIED_AI_LIBRARY_RULES_START -->"
END_MARK = "<!-- UNIFIED_AI_LIBRARY_RULES_END -->"


def strip_frontmatter(text: str) -> str:
    m = re.match(r"^---\s*\r?\n.*?\r?\n---\s*\r?\n?", text, re.S)
    return text[m.end():].strip() if m else text.strip()


def parse_fm(text: str):
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?", text, re.S)
    if not m:
        return "", ""
    fm = m.group(1)
    nm = re.search(r'^name:\s*(.+)$', fm, re.M)
    ds = re.search(r'^description:\s*"?(.+?)"?\s*$', fm, re.M)
    return (nm.group(1).strip() if nm else ""), (ds.group(1).strip() if ds else "")


def is_junction(p: Path) -> bool:
    if not p.exists() and not p.is_symlink():
        return False
    res = subprocess.run(
        ["powershell", "-NoProfile", "-Command", f"(Get-Item -LiteralPath '{p}' -Force).LinkType"],
        capture_output=True, text=True
    )
    return res.stdout.strip() in ("Junction", "SymbolicLink")


def remove_junction(p: Path):
    if p.exists() or p.is_symlink():
        subprocess.run(["cmd", "/c", "rmdir", str(p)], check=False, capture_output=True)


def make_junction(link: Path, target: Path):
    if link.exists() or link.is_symlink():
        remove_junction(link)
    subprocess.run(
        ["powershell", "-NoProfile", "-Command",
         f"New-Item -ItemType Junction -Path '{link}' -Target '{target}' | Out-Null"],
        check=True
    )


def get_link_target(p: Path) -> str:
    res = subprocess.run(
        ["powershell", "-NoProfile", "-Command", f"(Get-Item -LiteralPath '{p}' -Force).Target"],
        capture_output=True, text=True
    )
    return res.stdout.strip()


def copy_skill_dir(src: Path, dst: Path):
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main():
    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    RULES_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Split 79 skills into 29 active + 50 archive inside D:\Projects\AI-Library
    active_set = set(ACTIVE_SKILLS)
    all_dirs = sorted(d for d in OLD_SKILLS.iterdir() if d.is_dir())
    # Clear previous contents of active/archive cleanly before repopulating
    for d in list(ACTIVE_DIR.iterdir()):
        if d.is_dir():
            shutil.rmtree(d)
    for d in list(ARCHIVE_DIR.iterdir()):
        if d.is_dir():
            shutil.rmtree(d)

    act_count, arc_count = 0, 0
    for d in all_dirs:
        if d.name in active_set:
            copy_skill_dir(d, ACTIVE_DIR / d.name)
            act_count += 1
        else:
            copy_skill_dir(d, ARCHIVE_DIR / d.name)
            arc_count += 1

    print(f"Split complete: active={act_count}, archive={arc_count}, total={act_count+arc_count}")

    # 2. Copy & refine Tier 1 rules in D:\Projects\AI-Library\rules\
    for rname in ("core-baseline.md", "user-preferences.md"):
        shutil.copy2(OLD_RULES / rname, RULES_DIR / rname)

    auto_rule = """---
trigger: always_on
description: "3-tier skill routing: auto-selects 1-3 core skills from active-skills, reports what was used and why, and locates archived manual skills in on-demand-archive."
---

# Auto-Skill Selection & Reporting (3-Tier Setup)

1. **Smart selection (1–3 skills, max 4)**: For non-trivial tasks, proactively activate only complementary skills from active skills without waiting for `/skill-name`. Never mix competing methodology frameworks (pick ONE of `superpowers`, `gsd`, `addy-agent-skills`, or `elephant-goldfish-model`).
2. **Skip trivial chat**: Do not load `SKILL.md` files for simple factual questions.
3. **Report used skills**: Briefly tell the user which skill(s) you used and why (one line each, in their language).
4. **Codebase & quality auto-triggers**: Prefer `graphify` (check `graphify-out/GRAPH_REPORT.md` first if present) or `understand-anything` before reading dozens of files on large/unfamiliar repos; run `clean-code-guard` after non-trivial production code edits.
5. **Manual Archive (Tier 3)**: 50 specialized/reference skills live in `D:\\Projects\\AI-Library\\on-demand-archive\\` (never loaded by default to save tokens). Read from there ONLY when the user explicitly requests one by name.
"""
    (RULES_DIR / "auto-skill-selector.md").write_text(auto_rule, encoding="utf-8")

    # Build single combined UNIFIED_RULES.md for CLAUDE.md / GEMINI.md / AGENTS.md
    sections = []
    for rname in ("user-preferences.md", "core-baseline.md", "auto-skill-selector.md"):
        raw = (RULES_DIR / rname).read_text(encoding="utf-8")
        sections.append(strip_frontmatter(raw))
    unified = "\n\n---\n\n".join(sections) + "\n"
    (RULES_DIR / "UNIFIED_RULES.md").write_text(unified, encoding="utf-8")
    print(f"Unified rules built: {len(unified)} chars (~{len(unified)/4:.0f} tokens est.)")

    # 3. Re-point whole-folder skill junctions -> D:\Projects\AI-Library\active-skills
    whole_skill_links = [
        Path(r"C:\Users\Administrator\.gemini\config\skills"),
        Path(r"C:\Users\Administrator\.gemini\skills"),
        Path(r"C:\Users\Administrator\.cursor\skills"),
        Path(r"C:\Users\Administrator\.copilot\skills"),
        Path(r"C:\Users\Administrator\.qwen\skills"),
        Path(r"C:\Users\Administrator\.opencode\skills"),
    ]
    for lnk in whole_skill_links:
        if lnk.parent.exists():
            if is_junction(lnk) or not lnk.exists():
                make_junction(lnk, ACTIVE_DIR)
                print(f"[SKILL-JUNCTION] {lnk} -> {ACTIVE_DIR}")
            else:
                print(f"[WARN-NOT-JUNCTION] {lnk} skipped")

    # 4. Update merged per-skill junction dirs (remove old junctions pointing to OLD_SKILLS, add 29 active)
    merge_dirs = [
        Path(r"C:\Users\Administrator\.claude\skills"),
        Path(r"C:\Users\Administrator\.codex\skills"),
        Path(r"C:\Users\Administrator\.agents\skills"),
        Path(r"C:\Users\Administrator\.config\opencode\skills"),
    ]
    for md in merge_dirs:
        if not md.exists():
            continue
        removed = 0
        for child in list(md.iterdir()):
            if child.is_dir() and is_junction(child):
                tgt = get_link_target(child).lower()
                if tgt.startswith(str(OLD_SKILLS).lower()) or tgt.startswith(str(ACTIVE_DIR).lower()):
                    remove_junction(child)
                    removed += 1
        added = 0
        skipped = 0
        for s in sorted(ACTIVE_DIR.iterdir()):
            if not s.is_dir():
                continue
            dst = md / s.name
            if dst.exists():
                skipped += 1
            else:
                make_junction(dst, s)
                added += 1
        total_now = len([x for x in md.iterdir() if x.is_dir()])
        print(f"[MERGE] {md}: removed_old_links={removed} added={added} skipped={skipped} totalNow={total_now}")

    # 5. Propagate unified rules to ALL coding agents
    # Whole-folder rule junctions
    for rlink in (
        Path(r"C:\Users\Administrator\.gemini\config\rules"),
        Path(r"C:\Users\Administrator\.cursor\rules"),
    ):
        if rlink.parent.exists():
            if is_junction(rlink) or not rlink.exists():
                make_junction(rlink, RULES_DIR)
                print(f"[RULE-JUNCTION] {rlink} -> {RULES_DIR}")

    # Standalone rule files (CLAUDE.md, GEMINI.md, empty Codex AGENTS.md)
    for target_file in (
        Path(r"C:\Users\Administrator\.claude\CLAUDE.md"),
        Path(r"C:\Users\Administrator\.gemini\GEMINI.md"),
    ):
        if target_file.parent.exists():
            target_file.write_text(unified, encoding="utf-8")
            print(f"[RULE-FILE] {target_file} written ({len(unified)} chars)")

    # Safe merge into Codex AGENTS.md & OpenCode AGENTS.md
    block = f"{START_MARK}\n{unified.strip()}\n{END_MARK}\n"
    for ag_file in (
        Path(r"C:\Users\Administrator\.codex\AGENTS.md"),
        Path(r"C:\Users\Administrator\.config\opencode\AGENTS.md"),
    ):
        if not ag_file.parent.exists():
            continue
        existing = ag_file.read_text(encoding="utf-8", errors="ignore") if ag_file.exists() else ""
        if START_MARK in existing and END_MARK in existing:
            pattern = re.escape(START_MARK) + r".*?" + re.escape(END_MARK) + r"\s*"
            updated = re.sub(pattern, block, existing, flags=re.S)
        elif existing.strip():
            updated = existing.rstrip() + "\n\n---\n\n" + block
        else:
            updated = block
        ag_file.write_text(updated, encoding="utf-8")
        print(f"[RULE-MERGED] {ag_file} (total {len(updated)} chars)")

    # 6. Validate active skills frontmatter budget
    fm_chars = 0
    for d in sorted(ACTIVE_DIR.iterdir()):
        sm = d / "SKILL.md"
        if sm.exists():
            nm, ds = parse_fm(sm.read_text(encoding="utf-8", errors="ignore"))
            fm_chars += len(nm) + len(ds)
    print(f"\nACTIVE SKILLS FRONTMATTER: {fm_chars} chars (~{fm_chars/4:.0f} tokens est. vs 20,000 limit)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
