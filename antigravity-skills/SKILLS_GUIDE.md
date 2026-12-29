# Antigravity Global Skills Guide (48 Skills from 51 GitHub Repos)

All repositories and generated skills live on Drive `D:` under `D:\Projects\AntigravitySkills\` and are linked globally into Antigravity via an NTFS Junction:

- Global Antigravity discovery path: `C:\Users\Administrator\.gemini\config\skills` -> `D:\Projects\AntigravitySkills\skills`
- Cloned GitHub source repositories: `D:\Projects\AntigravitySkills\repos\`
- Total registered global skills: **48** (well within Antigravity's 20,000-token aggregate budget)

> **Important Note on Updating & Activation**:
> - Start a **new conversation** (or reload skills) for Antigravity to index the newly linked global skills.
> - You can trigger any skill automatically by describing the task, or explicitly by typing `/<skill-name>` (for example: `/superpowers`, `/karpathy-skills`, `/ui-ux-pro-max`).
> - To update a repository later without touching `C:`, run `git -C D:\Projects\AntigravitySkills\repos\<folder> pull` and re-run `python D:\Projects\AntigravitySkills\build_skills.py`.

---

## 1. Software Engineering & Agentic Workflows (التخطيط والبرمجة والهندسة)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/superpowers` | `obra/superpowers` | Bundle (15 skills) | Enforces brainstorming -> spec/plan -> TDD -> isolated git worktrees -> subagent execution -> verification before completion. | Any serious feature or bugfix where you want disciplined engineering instead of ad-hoc coding. |
| `/matt-pocock-skills` | `mattpocock/skills` | Bundle | Practical engineering skills: `/grill-me` interviews, `write-a-plan`, TDD, `codebase-design`, `diagnosing-bugs`, `ask-matt`, `code-review`. | Turning a rough idea into a concrete spec/plan or reviewing TypeScript/engineering quality. |
| `/ecc` | `affaan-m/ECC` | Bundle (331 skills) | Everything Claude Code: massive harness covering API design, backend/frontend patterns, security hardening, evals, TDD, and multi-agent OS. | Deep domain engineering patterns, security audits, or multi-language best practices. |
| `/karpathy-skills` | `forrestchang/andrej-karpathy-skills` | Pure Instruction | Enforces Andrej Karpathy's 4 coding rules: think before coding, simplicity first, surgical minimal diffs, goal-driven verification. | Always great as baseline discipline when editing existing codebases cleanly. |
| `/ponytail` | `DietrichGebert/ponytail` | Bundle | "Lazy senior developer" YAGNI mindset: rejects over-engineering, audits diffs/repos for bloat, and tracks tech debt. | Before/after implementing features to strip unnecessary abstractions and boilerplate. |
| `/gstack` | `garrytan/gstack` | Bundle | Garry Tan's role-based engineering suite (`autoplan`, `review`, `browse`, `benchmark`, shipping/QA workflows). | Running founder/staff-engineer style plan reviews, QA passes, and release checks. |
| `/gsd` | `open-gsd/gsd-core` | Bundle (146 skills) | Spec-driven multi-phase project execution (`gsd-discuss-phase`, `gsd-autonomous`, `gsd-audit-milestone`, `gsd-debug`, `gsd-code-review`). | Large multi-phase builds with milestones, state tracking, and phase-by-phase verification. |
| `/bmad-method` | `bmad-code-org/BMAD-METHOD` | Bundle (32 skills) | Agile AI-Driven Development coordinating PM, Architect, Dev, QA, brainstorming, and deep recon personas. | Full agile product lifecycle from discovery and PRD to architecture and stories. |
| `/addy-agent-skills` | `addyosmani/agent-skills` | Bundle (26 skills) | Addy Osmani's Google-inspired SDLC skills: spec-driven, doubt-driven, interview-me, incremental build, verification, review, and shipping. | End-to-end disciplined engineering following Google-style quality & review norms. |
| `/plannotator` | `backnotprop/plannotator` | Bundle + Optional UI/Plugin | Interactive human-in-the-loop review workspace to visually annotate plans, specs, artifacts, and code diffs. | Reviewing & annotating agent plans or code diffs visually before approving changes. |
| `/orca` | `stablyai/orca` | Bundle + Desktop App | Multi-agent desktop orchestrator & companion skills (`orca-cli`, computer-use, Android emulator, Jira/Linear). | Managing multiple coding agents, Android emulator tests, or Jira/Linear workflows. |
| `/t3-code` | `pingdotgg/t3code` | Control Plane App + Docs | Open-source unified web/desktop/mobile control plane by ping.gg for launching and monitoring agent threads. | Running/monitoring coding agent sessions across desktop, web, and mobile. |

---

## 2. Codebase Understanding, Reverse Engineering & Diagrams (فهم المشاريع والهندسة العكسية)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/graphify` | `Graphify-Labs/graphify` | Skill + Optional Python CLI (`graphifyy`) | Parses code, docs, SQL, and media via tree-sitter AST into a queryable knowledge graph to cut tokens and trace callers/blast radius. | Onboarding onto medium/large repos or tracing dependencies without burning context. |
| `/understand-anything` | `Egonex-AI/Understand-Anything` | Bundle | Maps unfamiliar codebases into interactive layered knowledge graphs, domain tours, diffs, and plain-English explanations. | Exploring a new codebase's layers, routes, and architecture visually. |
| `/archify` | `tt-a1i/archify` | Bundle | Converts ideas, plans, codebases, or PRs into interactive diagrams, architecture diagnoses, and simplification passes. | Architecture reviews, PR walkthroughs, and simplifying complex modules. |
| `/rea` | `morluto/rea` | Bundle | Reverse Engineer Anything: inspects apps, binaries, games, and websites down to internals to explain how features work and rebuild them. | Analyzing binaries, compiled apps, or opaque web/game mechanics. |
| `/diagram-design` | `cathrynlavery/diagram-design` | Pure Instruction | Generates crisp, self-contained HTML + SVG editorial diagrams across 54 diagram types matching your brand palette (no Mermaid slop). | Architecture diagrams, sequence flows, and visual documentation in HTML/SVG. |

---

## 3. UI/UX Design, Frontend Craft & Browser Testing (التصميم والواجهات والاختبار)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | Bundle | Design intelligence database: palettes, typography pairings, design systems, banners, brand guidelines, and slides. | Starting a new web/mobile UI or design system with cohesive aesthetics. |
| `/taste-skill` | `Leonxlnx/taste-skill` | Pure Instruction | Opinionated frontend design-taste rules enforcing refined layouts, typography, spatial rhythm, and visual craft. | Preventing generic "AI slop" templates when building landing pages or web apps. |
| `/impeccable` | `pbakaus/impeccable` | Bundle | Frontend design-director toolkit by Paul Bakaus for auditing, critiquing, polishing, animating, and elevating UI fidelity. | Polishing an existing frontend UI, micro-interactions, and visual details. |
| `/playwright-skill` | `lackeyjb/playwright-skill` + `microsoft/playwright-cli` | Skill + Optional CLI | Browser automation and CLI workflows for E2E tests, screenshots, selectors, tracing, and responsive UI checks. | Automated QA testing, capturing screenshots, or reproducing browser bugs. |
| `/awesome-design-md` | `VoltAgent/awesome-design-md` | Reference Library (134 `DESIGN.md`) | Curated library of 134 brand design-system files (`DESIGN.md` for Apple, Linear, Vercel, Stripe, etc.). | Giving AI agents exact brand colors, typography, and layout rules via `DESIGN.md`. |
| `/cli-anything` | `HKUDS/CLI-Anything` | Bundle (150+ harnesses) | Makes GUI software agent-native via structured CLI wrappers with JSON outputs (Blender, Audacity, QGIS, Calibre, Browser). | Controlling desktop/GUI apps reliably from agents via CLI instead of fragile GUI clicks. |
| `/vercel-agent-skills` | `vercel-labs/agent-skills` | Bundle (9 skills) | Official Vercel skills: React/Next.js best practices, composition patterns, React Native, view transitions, and Vercel deploy/optimize. | Building, optimizing, or deploying React, Next.js, and React Native apps. |

---

## 4. Video, Motion Graphics, Presentations & Writing (الفيديو والعروض والكتابة)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/open-montage` | `OpenMontageInc/OpenMontage` | Bundle | Agentic video production studio pipeline: idea -> script -> storyboard -> asset gen -> TTS -> edit -> render. | End-to-end programmatic video production inside an agent workflow. |
| `/hyperframes` | `heygen-com/hyperframes` | Bundle + Optional CLI (`npx hyperframes`) | HTML/CSS/GSAP video composition and frame-accurate MP4 rendering by HeyGen (kinetic typography, promos, changelog videos). | Building motion graphics, product launch videos, or website-to-video promos in code. |
| `/lemo-opuscar` | `lemomo-ai/lemo-opuscar` | Bundle | Code-driven mini-film studio with 99 visual/animation styles using HTML5 Canvas/WebGL, audio, and FFmpeg without AI video models. | Creative visual explainers, animated short films, or stylized programmatic motion. |
| `/ppt-master` | `hugohe3/ppt-master` | Skill + Scripts | Converts documents or ideas into natively editable PowerPoint (`.pptx`) decks with SVG charts and speaker notes. | Generating real editable PowerPoint presentations (not static screenshots). |
| `/anthropic-skills` | `anthropics/skills` | Bundle | Official Anthropic catalog for `docx`, `xlsx`, `pptx`, `pdf`, `frontend-design`, `algorithmic-art`, `mcp-builder`, and `skill-creator`. | Office document generation, Anthropic-standard skills, or building MCP servers. |
| `/humanizer` | `blader/humanizer` | Pure Instruction | Strips AI writing clichés, em-dash overuse, filler, and robotic patterns based on Wikipedia's "Signs of AI Writing". | Polishing marketing copy, docs, posts, articles, or emails to sound human. |
| `/ffmpeg-skill` | `kajisho5/ffmpeg-skill` | Skill + Local Python/FFmpeg | Local FFmpeg video & audio editor: cut, join, reframe, captions, overlays, silence removal, loudness, platform exports. | Editing real video/audio files locally with FFmpeg + Python stdlib (no cloud/API keys). |
| `/blender-skills` | `arjun988/blender-skills` | Bundle (95+ skills) | 95+ specialized Blender 3D skills: modeling, animation, shading, archviz, lighting, optimization, Blender MCP. | Creating/optimizing 3D scenes, animations, materials, and archviz in Blender. |

---

## 5. Research, Web Scraping, Marketing & Career (البحث والتسويق والشغل)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/last30days` | `mvanhorn/last30days-skill` | Skill + Optional Python/Search | Researches the past 30 days of discussions and trends on Reddit, X, YouTube, Hacker News, and web ranked by engagement. | Market/topic research, checking what developers or users are saying right now. |
| `/agent-reach` | `Panniantong/Agent-Reach` | Skill + Optional Python CLI | Zero-API-fee social & web reading CLI across X/Twitter, Reddit, YouTube, GitHub, RSS, and web pages. | Pulling content from social platforms or videos without paid API keys. |
| `/firecrawl` | `firecrawl/skills` | Bundle + Optional CLI/API | Firecrawl web-data skills for live web search, clean markdown scraping, full-site crawling, and structured extraction. | Extracting clean structured data or documentation from websites. |
| `/marketing-skills` | `coreyhaines31/marketingskills` | Bundle | Growth & marketing playbooks: CRO, copywriting, SEO, AI-SEO, pricing, launches, ads, email sequences, and analytics. | Optimizing landing pages, funnels, positioning, SEO, and launch campaigns. |
| `/career-ops` | `santifer/career-ops` | Skill + Optional Tooling | AI job search pipeline: evaluates job descriptions, scores fit vs CV, tailors ATS-friendly resumes, and tracks applications. | Job hunting, tailoring CVs for specific roles, and managing applications. |

---

## 6. Token Optimization, Memory, Routing & Focus (توفير التوكنز والذاكرة والتركيز)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/caveman` | `JuliusBrussee/caveman` | Bundle | Ultra-terse communication mode and prompt/memory compression ("why use many token when few token do trick"). | Fast, low-token coding sessions without conversational fluff. |
| `/rtk` | `rtk-ai/rtk` | CLI Proxy Tool + Docs | Rust Token Killer: intercepts and compresses noisy CLI outputs (`git`, `npm`, `pytest`, `docker`) by 60–90%. | Heavy terminal sessions where test/build logs eat up context tokens. |
| `/headroom` | `headroomlabs-ai/headroom` | Skill + Optional Proxy | Compresses bulky tool outputs, JSON payloads, logs, and RAG chunks before they enter the LLM context window. | Reducing API token usage on data-heavy or log-heavy workflows. |
| `/context-mode` | `mksglu/context-mode` | Local MCP Plugin + Docs | Sandboxes bulky tool outputs and indexes them locally with SQLite FTS5 to cut context token usage by up to 98%. | Keeping huge logs/JSON/reads out of the agent context window locally. |
| `/claude-mem` | `thedotmack/claude-mem` | Bundle + Optional Plugin | Persistent cross-session memory engine (SQLite + search) that captures session observations and restores past context. | Long multi-day projects where you don't want to re-explain past decisions. |
| `/omniroute` | `cheaper-inference/OmniRoute` | Bundle + Optional Gateway | Local multi-provider AI gateway skills: routing, quota fallback, model aliasing, and OpenAI-compatible endpoints. | Routing multiple LLM providers/accounts with automatic fallback. |
| `/free-llm-api` | `mnfst/awesome-free-llm-apis` + `raullenchai/free-llm-api-resources` | Reference Skill | Curated directories of legitimate permanent free-tier LLM APIs (Gemini, Groq, OpenRouter, NVIDIA NIM, Mistral) with limits. | Finding free API endpoints, rate limits, and OpenAI-compatible base URLs. |
| `/i-have-adhd` | `ayghri/i-have-adhd` | Pure Instruction | ADHD-friendly output format: leads with the next concrete action, numbered steps, state restatement, and zero tangents. | Whenever you want crisp, high-signal, easy-to-follow responses without walls of text. |

---

## 7. Security & NVIDIA Ecosystem (الأمان وبيئة إنفيديا)

| Slash Command | Source Repo | Type | What It Does | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| `/nvidia-skillspector` | `NVIDIA/SkillSpector` | Skill + Optional Scanner | Security scanner for auditing third-party AI skills for prompt injection, data exfiltration, and supply-chain risks. | Before trusting or installing any new external skill/MCP from the internet. |
| `/nvidia-skills` | `NVIDIA/skills` | Bundle | Official NVIDIA agent skills & plugins for CUDA, NeMo, Physical AI, Cosmos Data Factory, robotics, and RAG pipelines. | GPU/CUDA optimization, NeMo workflows, or NVIDIA AI stack development. |
| `/cloudflare-security-audit` | `cloudflare/security-audit-skill` | Pure Instruction | Multi-phase application, auth, API, and infrastructure security assessment methodology by Cloudflare. | Running thorough security audits on apps, APIs, auth flows, and infrastructure configs. |

---

## Recommended Power Combos (خلطات قوية للشغل)

1. **بناء مشروع أو ميزة جديدة من الصفر (Full-Stack Engineering)**:
   - `/karpathy-skills` + `/superpowers` (أو `/gsd` للمشاريع الكبيرة ذات المراحل المتعددة) + `/ponytail` للمراجعة ومنع التعقيد الزائد.
2. **تصميم واجهة موقع أو تطبيق احترافي (Frontend & UI/UX)**:
   - `/ui-ux-pro-max` + `/taste-skill` + `/impeccable` + `/playwright-skill` (لاختبار الواجهة بصريًا بعد البناء).
3. **فهم كود مشروع كبير أو قديم بسرعة (Repo Onboarding)**:
   - `/graphify` + `/understand-anything` + `/archify` + `/diagram-design`.
4. **صناعة محتوى أو فيديو برمجي أو برزنتيشن (Content, Video & Slides)**:
   - `/open-montage` أو `/hyperframes` أو `/lemo-opuscar` للفيديو + `/ppt-master` للعروض + `/humanizer` لتلميع النصوص.
5. **بحث سوق وتسويق وإطلاق منتج (Research & Growth)**:
   - `/last30days` + `/agent-reach` أو `/firecrawl` + `/marketing-skills` + `/humanizer`.
6. **توفير التوكنز والسرعة والتركيز (Speed & Cost Optimization)**:
   - `/caveman` + `/i-have-adhd` + `/rtk` + `/headroom` (+ `/omniroute` و `/free-llm-api` لو بتستخدم APIs مجانية).
