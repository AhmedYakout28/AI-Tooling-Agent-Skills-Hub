import concurrent.futures
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(r"D:\Projects\AI-Library")
TMP = BASE / "_tmp"

# (category_folder, local_name, github_slug)
REPOS = [
    # --- skills (pure agent skills, prompts, subagents, templates) ---
    ("skills", "elephant-goldfish-model", "google/elephant-goldfish-model"),
    ("skills", "claude-seo", "AgriciDaniel/claude-seo"),
    ("skills", "claude-ads", "AgriciDaniel/claude-ads"),
    ("skills", "geo-seo-claude", "zubair-trabzada/geo-seo-claude"),
    ("skills", "knowledge-work-plugins", "anthropics/knowledge-work-plugins"),
    ("skills", "bughunter", "awarexone/Agentic-Bug-Hunter"),
    ("skills", "agency-agents", "msitarzewski/agency-agents"),
    ("skills", "awesome-claude-code-subagents", "VoltAgent/awesome-claude-code-subagents"),
    ("skills", "hallmark", "Nutlope/hallmark"),
    ("skills", "unslop", "heydamir/unslop"),
    ("skills", "claude-code-templates", "davila7/claude-code-templates"),
    ("skills", "awesome-claude-code", "hesreallyhim/awesome-claude-code"),
    ("skills", "logo-design-claude-skills", "rampstackco/claude-skills"),
    ("skills", "brag", "latent-spaces/brag"),
    ("skills", "claude-jarvis", "UpayanGhosh/claude-jarvis"),
    ("skills", "ai-agents-community", "m7mdknight/ai-agents-community"),

    # --- mcp-and-tools (MCP servers, automation libs, UI systems, proxies) ---
    ("mcp-and-tools", "context7", "upstash/context7"),
    ("mcp-and-tools", "chrome-devtools-mcp", "ChromeDevTools/chrome-devtools-mcp"),
    ("mcp-and-tools", "playwright-mcp", "microsoft/playwright-mcp"),
    ("mcp-and-tools", "browser-use", "browser-use/browser-use"),
    ("mcp-and-tools", "agent-browser", "vercel-labs/agent-browser"),
    ("mcp-and-tools", "composio", "ComposioHQ/composio"),
    ("mcp-and-tools", "n8n-mcp", "czlonkowski/n8n-mcp"),
    ("mcp-and-tools", "21st-magic-mcp", "21st-dev/magic-mcp"),
    ("mcp-and-tools", "astryx", "meta/astryx"),
    ("mcp-and-tools", "uiverse-galaxy", "uiverse-io/galaxy"),
    ("mcp-and-tools", "claude-task-master", "eyaltoledano/claude-task-master"),
    ("mcp-and-tools", "llm-council", "karpathy/llm-council"),
    ("mcp-and-tools", "free-claude-code", "Alishahryar1/free-claude-code"),
    ("mcp-and-tools", "remotion", "remotion-dev/remotion"),
    ("mcp-and-tools", "chatterbox", "resemble-ai/chatterbox"),

    # --- apps-to-install (full standalone apps/platforms, cloned only, NOT installed) ---
    ("apps-to-install", "open-design", "nexu-io/open-design"),
    ("apps-to-install", "coolify", "coollabsio/coolify"),
    ("apps-to-install", "paperclip", "paperclipai/paperclip"),
    ("apps-to-install", "handy", "cjpais/Handy"),
    ("apps-to-install", "postiz-app", "gitroomhq/postiz-app"),
    ("apps-to-install", "autoclip", "zhouxiaoka/AutoClip"),
    ("apps-to-install", "twenty", "twentyhq/twenty"),
    ("apps-to-install", "openmotion", "nexu-io/openmotion"),
    ("apps-to-install", "open-generative-ai", "Anil-matcha/Open-Generative-AI"),
    ("apps-to-install", "voicestudio", "debpalash/VoiceStudio"),
    ("apps-to-install", "appflowy", "AppFlowy-IO/AppFlowy"),
    ("apps-to-install", "cal-diy", "calcom/cal.diy"),
    ("apps-to-install", "cap", "CapSoftware/Cap"),
    ("apps-to-install", "openproject", "opf/openproject"),
    ("apps-to-install", "open-seo", "every-app/open-seo"),
    ("apps-to-install", "chatwoot", "chatwoot/chatwoot"),
    ("apps-to-install", "rustyfiles", "gelenmedya/rustyfiles"),
]


def dir_size_bytes(path: Path) -> int:
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            try:
                total += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    return total


def clone_one(item):
    cat, name, slug = item
    target = BASE / cat / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if (target / ".git").exists():
        chk = subprocess.run(["git", "-C", str(target), "rev-parse", "--verify", "HEAD"], capture_output=True, text=True)
        if chk.returncode == 0:
            sz = dir_size_bytes(target) / (1024 * 1024)
            return cat, name, slug, True, sz, "already cloned"

    env = os.environ.copy()
    env["TEMP"] = str(TMP)
    env["TMP"] = str(TMP)
    env["GIT_TERMINAL_PROMPT"] = "0"
    url = f"https://github.com/{slug}.git"
    last_err = ""
    for attempt in (1, 2):
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)
        cmd = [
            "git", "-c", "core.longpaths=true",
            "clone", "--depth", "1", "--single-branch",
            url, str(target),
        ]
        try:
            res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=300)
            if res.returncode == 0 and (target / ".git").exists():
                sz = dir_size_bytes(target) / (1024 * 1024)
                return cat, name, slug, True, sz, f"cloned (attempt {attempt})"
            last_err = (res.stderr or res.stdout or f"rc={res.returncode}").strip()[:200]
        except subprocess.TimeoutExpired:
            last_err = "timeout after 300s"
        time.sleep(2)
    return cat, name, slug, False, 0.0, last_err


def main() -> int:
    TMP.mkdir(parents=True, exist_ok=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        for res in pool.map(clone_one, REPOS):
            cat, name, slug, ok, sz, msg = res
            tag = "OK" if ok else "FAIL"
            print(f"[{tag}] {cat}/{name} ({slug}) {sz:.1f} MB -> {msg}", flush=True)
            results.append(res)

    failed = [r for r in results if not r[3]]
    totals = {}
    for cat, _, _, ok, sz, _ in results:
        if ok:
            totals[cat] = totals.get(cat, 0.0) + sz
    grand = sum(totals.values())
    print("\n=== TOTALS ===")
    for k, v in sorted(totals.items()):
        print(f"  {k}: {v:.1f} MB")
    print(f"  GRAND TOTAL NEW: {grand:.1f} MB ({grand/1024:.2f} GB)")
    print(f"Summary: {len(results)-len(failed)}/{len(results)} succeeded, {len(failed)} failed.")
    if failed:
        for cat, name, slug, _, _, msg in failed:
            print(f"  FAIL: {cat}/{name} ({slug}): {msg}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
