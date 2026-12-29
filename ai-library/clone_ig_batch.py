import concurrent.futures
import os
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(r"D:\Projects\AI-Library")
TMP = BASE / "_tmp"

REPOS = [
    # --- skills (17) ---
    ("skills", "claude-blog", "AgriciDaniel/claude-blog"),
    ("skills", "ai-marketing-claude", "zubair-trabzada/ai-marketing-claude"),
    ("skills", "ai-marketing-skills", "ericosiu/ai-marketing-skills"),
    ("skills", "ads-audit-claude", "tapanshah/ads-audit-claude"),
    ("skills", "social-media-skills", "charlie947/social-media-skills"),
    ("skills", "content-skills", "vyralcontent/content-skills"),
    ("skills", "n8n-skills", "czlonkowski/n8n-skills"),
    ("skills", "hormozi-ai-skill", "viclaranja/hormozi-ai-skill"),
    ("skills", "wondelai-skills", "wondelai/skills"),
    ("skills", "claude-skills-llm-council", "aiwithremy/claude-skills-llm-council"),
    ("skills", "hormozi-skills", "alexsmedile/hormozi-skills"),
    ("skills", "hormozi-cold-outreach", "rediumvex/hormozi-sales-cold-outreach-claude"),
    ("skills", "public-apis", "public-apis/public-apis"),
    ("skills", "awesome-mcp-servers", "punkpeye/awesome-mcp-servers"),
    ("skills", "awesome-llm-apps", "Shubhamsaboo/awesome-llm-apps"),
    ("skills", "awesome", "sindresorhus/awesome"),
    ("skills", "free-for-dev", "ripienaar/free-for-dev"),
    # --- mcp-and-tools (15) ---
    ("mcp-and-tools", "firecrawl-mcp-server", "firecrawl/firecrawl-mcp-server"),
    ("mcp-and-tools", "exa-mcp-server", "exa-labs/exa-mcp-server"),
    ("mcp-and-tools", "google-workspace-mcp", "taylorwilsdon/google_workspace_mcp"),
    ("mcp-and-tools", "open-seo-mcp-skills", "Ryze-AI-Adgent/open-seo-mcp-skills"),
    ("mcp-and-tools", "mcp-gsc", "AminForou/mcp-gsc"),
    ("mcp-and-tools", "dataforseo-mcp", "dataforseo/mcp-server-typescript"),
    ("mcp-and-tools", "resend-mcp", "resend/mcp-send-email"),
    ("mcp-and-tools", "posthog-mcp", "PostHog/mcp"),
    ("mcp-and-tools", "meta-ads-mcp", "pipeboard-co/meta-ads-mcp"),
    ("mcp-and-tools", "google-ads-mcp", "googleads/google-ads-mcp"),
    ("mcp-and-tools", "facebook-ads-mcp", "gomarble-ai/facebook-ads-mcp-server"),
    ("mcp-and-tools", "google-analytics-mcp", "googleanalytics/google-analytics-mcp"),
    ("mcp-and-tools", "elevenlabs-mcp", "elevenlabs/elevenlabs-mcp"),
    ("mcp-and-tools", "stripe-agent-toolkit", "stripe/agent-toolkit"),
    ("mcp-and-tools", "scrapling", "D4Vinci/Scrapling"),
    # --- apps-to-install (3) ---
    ("apps-to-install", "activepieces", "activepieces/activepieces"),
    ("apps-to-install", "langflow", "langflow-ai/langflow"),
    ("apps-to-install", "openhands", "All-Hands-AI/OpenHands"),
]


def force_rm(path: Path):
    def onerr(func, p, exc_info):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    if path.exists():
        shutil.rmtree(path, onerror=onerr)


def pack_and_disk_mb(target: Path):
    pack_b = 0
    pdir = target / ".git" / "objects" / "pack"
    if pdir.exists():
        for f in pdir.iterdir():
            if f.is_file() and f.suffix == ".pack":
                try:
                    pack_b += f.stat().st_size
                except OSError:
                    pass
    disk_b = 0
    for root, _, files in os.walk(target):
        for fn in files:
            try:
                disk_b += os.path.getsize(os.path.join(root, fn))
            except OSError:
                pass
    return pack_b / (1024 * 1024), disk_b / (1024 * 1024)


def clone_one(item):
    cat, name, slug = item
    target = BASE / cat / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if (target / ".git").exists():
        chk = subprocess.run(["git", "-C", str(target), "rev-parse", "--verify", "HEAD"], capture_output=True)
        if chk.returncode == 0:
            pk, dk = pack_and_disk_mb(target)
            return cat, name, slug, True, pk, dk, "already cloned"

    env = os.environ.copy()
    env["TEMP"] = str(TMP)
    env["TMP"] = str(TMP)
    env["GIT_TERMINAL_PROMPT"] = "0"
    url = f"https://github.com/{slug}.git"
    last_err = ""
    for attempt in (1, 2):
        force_rm(target)
        cmd = [
            "git", "-c", "core.longpaths=true",
            "-c", "http.lowSpeedLimit=1000", "-c", "http.lowSpeedTime=60",
            "clone", "--depth", "1", "--single-branch",
            url, str(target),
        ]
        try:
            res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=300)
            if res.returncode == 0 and (target / ".git").exists():
                pk, dk = pack_and_disk_mb(target)
                return cat, name, slug, True, pk, dk, f"cloned (attempt {attempt})"
            last_err = (res.stderr or res.stdout or f"rc={res.returncode}").strip()[:180]
        except subprocess.TimeoutExpired:
            last_err = "timeout after 300s"
        time.sleep(2)
    force_rm(target)
    return cat, name, slug, False, 0.0, 0.0, last_err


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        for res in pool.map(clone_one, REPOS):
            cat, name, slug, ok, pk, dk, msg = res
            tag = "OK" if ok else "FAIL"
            print(f"[{tag}] {cat}/{name} ({slug}) net~{pk:.1f}MB disk={dk:.1f}MB -> {msg}", flush=True)
            results.append(res)

    shutil.rmtree(TMP, ignore_errors=True)
    ok_res = [r for r in results if r[3]]
    fail_res = [r for r in results if not r[3]]
    tot_pk = sum(r[4] for r in ok_res)
    tot_dk = sum(r[5] for r in ok_res)
    print(f"\n=== IG BATCH SUMMARY ===")
    print(f"Succeeded: {len(ok_res)}/{len(results)} | Failed: {len(fail_res)}")
    print(f"Net download (compressed pack): ~{tot_pk:.1f} MB ({tot_pk/1024:.2f} GB)")
    print(f"Disk size: {tot_dk:.1f} MB ({tot_dk/1024:.2f} GB)")
    for cat, name, slug, _, _, _, msg in fail_res:
        print(f"  FAIL: {cat}/{name} ({slug}): {msg}")
    return 0 if not fail_res else 1


if __name__ == "__main__":
    sys.exit(main())
