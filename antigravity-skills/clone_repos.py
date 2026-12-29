import concurrent.futures
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(r"D:\Projects\AntigravitySkills")
REPOS_DIR = BASE_DIR / "repos"
TMP_DIR = BASE_DIR / "_tmp"

REPOS = [
    ("superpowers", "obra/superpowers"),
    ("matt-pocock-skills", "mattpocock/skills"),
    ("ecc", "affaan-m/ECC"),
    ("karpathy-skills", "forrestchang/andrej-karpathy-skills"),
    ("anthropic-skills", "anthropics/skills"),
    ("ponytail", "DietrichGebert/ponytail"),
    ("agent-reach", "Panniantong/Agent-Reach"),
    ("graphify", "Graphify-Labs/graphify"),
    ("rea", "morluto/rea"),
    ("last30days", "mvanhorn/last30days-skill"),
    ("understand-anything", "Egonex-AI/Understand-Anything"),
    ("career-ops", "santifer/career-ops"),
    ("gstack", "garrytan/gstack"),
    ("caveman", "JuliusBrussee/caveman"),
    ("claude-mem", "thedotmack/claude-mem"),
    ("headroom", "headroomlabs-ai/headroom"),
    ("gsd", "gsd-build/get-shit-done"),
    ("bmad-method", "bmad-code-org/BMAD-METHOD"),
    ("ui-ux-pro-max", "nextlevelbuilder/ui-ux-pro-max-skill"),
    ("taste-skill", "Leonxlnx/taste-skill"),
    ("diagram-design", "cathrynlavery/diagram-design"),
    ("open-montage", "OpenMontageInc/OpenMontage"),
    ("hyperframes", "heygen-com/hyperframes"),
    ("humanizer", "blader/humanizer"),
    ("i-have-adhd", "ayghri/i-have-adhd"),
    ("marketing-skills", "coreyhaines31/marketingskills"),
    ("playwright-skill", "lackeyjb/playwright-skill"),
    ("playwright-cli", "microsoft/playwright-cli"),
    ("archify", "tt-a1i/archify"),
    ("impeccable", "pbakaus/impeccable"),
    ("ppt-master", "hugohe3/ppt-master"),
    ("omniroute", "cheaper-inference/OmniRoute"),
    ("rtk", "rtk-ai/rtk"),
    ("free-llm-api-resources", "raullenchai/free-llm-api-resources"),
    ("awesome-free-llm-apis", "mnfst/awesome-free-llm-apis"),
    ("lemo-opuscar", "lemomo-ai/lemo-opuscar"),
    ("nvidia-skillspector", "NVIDIA/SkillSpector"),
    ("nvidia-skills", "NVIDIA/skills"),
    ("firecrawl", "firecrawl/skills"),
    ("awesome-design-md", "VoltAgent/awesome-design-md"),
    ("ffmpeg-skill", "kajisho5/ffmpeg-skill"),
    ("blender-skills", "arjun988/blender-skills"),
    ("plannotator", "backnotprop/plannotator"),
    ("context-mode", "mksglu/context-mode"),
    ("cli-anything", "HKUDS/CLI-Anything"),
    ("orca", "stablyai/orca"),
    ("t3-code", "pingdotgg/t3code"),
    ("vercel-agent-skills", "vercel-labs/agent-skills"),
    ("cloudflare-security-audit", "cloudflare/security-audit-skill"),
    ("addy-agent-skills", "addyosmani/agent-skills"),
]


def clone_one(item: tuple[str, str]) -> tuple[str, str, bool, str]:
    local_name, slug = item
    target = REPOS_DIR / local_name
    if (target / ".git").exists():
        chk = subprocess.run(["git", "-C", str(target), "rev-parse", "--verify", "HEAD"], capture_output=True, text=True)
        if chk.returncode == 0:
            return local_name, slug, True, "already cloned"

    env = os.environ.copy()
    env["TEMP"] = str(TMP_DIR)
    env["TMP"] = str(TMP_DIR)
    env["GIT_TERMINAL_PROMPT"] = "0"

    url = f"https://github.com/{slug}.git"
    last_err = ""
    for attempt in range(1, 3):
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)
        cmd = [
            "git",
            "-c",
            "core.longpaths=true",
            "clone",
            "--depth",
            "1",
            "--single-branch",
            url,
            str(target),
        ]
        try:
            res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=600)
            if res.returncode == 0 and (target / ".git").exists():
                return local_name, slug, True, f"cloned (attempt {attempt})"
            last_err = (res.stderr or res.stdout or f"rc={res.returncode}").strip()
        except subprocess.TimeoutExpired:
            last_err = "timeout after 600s"
        time.sleep(2)

    return local_name, slug, False, last_err


def dir_size_bytes(path: Path) -> int:
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            fp = os.path.join(root, f)
            try:
                total += os.path.getsize(fp)
            except OSError:
                pass
    return total


def main() -> int:
    REPOS_DIR.mkdir(parents=True, exist_ok=True)
    TMP_DIR.mkdir(parents=True, exist_ok=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for res in pool.map(clone_one, REPOS):
            local_name, slug, ok, msg = res
            status = "OK" if ok else "FAIL"
            print(f"[{status}] {local_name} ({slug}) -> {msg}", flush=True)
            results.append(res)

    failed = [r for r in results if not r[2]]
    total_mb = dir_size_bytes(REPOS_DIR) / (1024 * 1024)
    print(f"\nSummary: {len(results) - len(failed)}/{len(results)} succeeded, {len(failed)} failed.")
    print(f"Total size in {REPOS_DIR}: {total_mb:.2f} MB")
    if failed:
        print("Failed repos:")
        for local_name, slug, _, msg in failed:
            print(f"  - {local_name} ({slug}): {msg}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
