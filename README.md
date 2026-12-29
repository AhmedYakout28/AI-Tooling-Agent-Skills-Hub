# AI Agent Skills Hub & Orchestration Toolkit

A curated automation toolkit built by **Ahmed Yakout** to organize, fetch, publish, and maintain a unified **3-tier AI coding agent skill library** and engineering rule set across local development tools.

> **Note on Credits:** This repository contains **only the custom orchestration scripts, catalog index, guides, and operating rules**. Upstream open-source skills and repositories fetched by the clone scripts remain owned by their respective authors and licenses and are not redistributed here.

## Contents
### `ai-library/`
- `CATALOG.md` — Structured catalog indexing skills across active and on-demand tiers.
- `setup_unified_hub.py` — Unified skill hub directory builder and junction/link manager.
- `publish_global_skills.py` — Publishes active skills to configured local agent roots.
- `clone_library.py` / `clone_ig_batch.py` — Automated fetch scripts referencing upstream open-source repositories.

### `antigravity-skills/`
- `build_skills.py` — Skill packaging and metadata normalization helper.
- `clone_repos.py` — Upstream repository sync helper.
- `SKILLS_GUIDE.md` — Plain-language reference guide describing the curated skill workflows.

### `rules/`
- `UNIFIED_RULES.md`, `core-baseline.md`, `auto-skill-selector.md`, `user-preferences.md` — Reusable agent engineering and efficiency guardrails.

## Usage
Review paths inside each setup script before running locally, then execute the scripts with Python 3.11+ on a writable workspace drive.

## Author
**Ahmed Yakout**
