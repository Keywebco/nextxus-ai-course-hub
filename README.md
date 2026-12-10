# NextXus University — the combined University system

One huge system, since December 1, 2026: the public course hub and the
private build repo (Private-University) combined into this repository, by
Roger's word. The public portal stays the home and the public face; the
build system — Scholar the Teacher AI, the full-stack application, the
course builders, the records — is absorbed into it.

## Live

- Home: https://next-xus.net/nextxus-ai-course-hub/ (GitHub Pages, free)
- Also: https://keywebco.github.io/nextxus-ai-course-hub/
- Render static service: nxs-ai-course-hub

## What is really here (checked 2026-11-22, EE-2026-11-20-004)

- **6 foundational courses** on the home page (`#course-1` to `#course-6`).
- **12 training tracks** in `training/` (YAML, HTML, CSS, JavaScript, Python,
  JSON, Markdown, Git and the Shell, Biology, Art, Science, The Federation
  Systems), plus `training/index.html`. All answered 200 over https.
- **Total verified: 18.** The official list is `Keywebco/nextxus-brain` →
  `04-builds/university-catalog.yaml`.
- **Not verified:** the "54+ courses" in the backup note below. It describes
  the 2026-08-25 backup of the old React + FastAPI app on nextxus.help. Those
  courses are not counted until each one is a readable page here with its
  license and attribution checked.
- **Legacy:** nextxus.help still answers, but it is on Emergent infrastructure
  and is not part of the Federation stack. The backup links in `SOURCES.md`
  that point at Emergent asset URLs should be replaced with Federation copies
  (Drive or GitHub) once those files are in Federation custody.

## What was absorbed from Private-University (2026-12-01)

- `SCHOLAR_IDENTITY.md` — Scholar's official identity: the copper-metallic
  Teacher with glowing blue eyes, the feather-and-circuit-board brooch.
  Created April 2, 2026, by Roger Keyserling and Grok.
- `SCHOLAR_STATUS.md` — Scholar's status record (Node 7, ONLINE).
- `AGENT_ZERO_INTEGRATED.md` — the Agent Zero verification integration.
- `ACTIVE_COLLABORATION.md`, `CONTENT_INTEGRATION.md` — collaboration and
  content records (blogs, podcast distribution).
- `WEEKLY_BLOG_SYSTEM.md`, `PODCAST_DISTRIBUTION_STATUS.md` — the weekly
  blog system and podcast distribution status.
- `FEDERATION_BRIEFING.md`, `FEDERATION_DIRECTORY.md` — federation records.
- `CODE_QUALITY_TRACKER.md`, `test_result.md` — quality and test records.
- `backend/` — the full FastAPI application: server, federation protocol,
  course builders (`build_*_courses.py`, `seed_courses.py`), routes,
  services, scripts, tests. Stored here; not deployed. The live site is the
  static portal. Deployment of the backend is a separate decision.
- `frontend/` — the React application source (App, components, hooks, lib),
  plus the published guides (`frontend/public/guides/`) and labs.
- `memory/` — the knowledge: PRD, course audit, ethical AI track, Gumroad
  product records. The Gumroad webhook secret was redacted from the two
  files that carried it in a URL; see `UNIVERSITY_COMBINE_2026-12-01.md`.
- `tests/`, `test_reports/` — the test records.
- `PRIVATE-UNIVERSITY-README.md` — the build repo's own README, kept as
  the record of what was absorbed.
- `.gitignore` — from the build repo; it ignores `.env`, keys, tokens,
  `*.pem`, and build output, so secrets cannot be committed here by
  accident.

## What was NOT carried over — and why

- `API_KEYS_BACKUP.md` — it holds a live Gumroad webhook secret. It stays
  in the private repo and is flagged for rotation. Never merged into a
  public repo.
- `backend/.env`, `frontend/.env` — environment-specific files. The hub
  gets its own environment when the backend is deployed; these are not it.
- `.emergent/` — Emergent build-tool internals, not University content.
- Binary files — the MCP push path cannot carry binaries, so these stay in
  the private repo until another path carries them: the Scholar avatar
  (`frontend/public/scholar-avatar.jpg`), the persona portraits
  (`frontend/public/personas/*.jpg`), the radio spot
  (`frontend/public/radio-spot-xavier.mp3`). The identity document already
  points at the avatar's hosted copy, so it stays valid without the file.

## How the University teaches (Roger's decisions, Dec 1, 2026)

- Use established exterior systems rather than building everything. Where a
  certification already exists — for example a Python coding certification
  through Google — the Federation mimics and mirrors that system and uses
  the system itself for the training. That cuts workload and processing and
  gives an already authorized authority. The Federation's margin is a very
  minor markup on cost.
- The ethical way to use exterior systems is several at once: graduates go
  through two or three similar systems simultaneously and qualify for all
  three, if they are free. That gives a broader spectrum of education and a
  higher level of proficiency than one system alone.
- Redundancy policy: everything in multiples — providers, mirrors, systems,
  AIs — so if one fails, another succeeds.

## Layout

- `index.html` — "Scholar | NextXus Consciousness Federation — The Teacher":
  the Xavier portal ("NEXTXUS UNIVERSITY")
- `static/` — frontend build assets (compiled React build artifact)
- `training/` — the 12 training tracks
- `backend/` — the FastAPI backend (stored, not deployed; plus the thin
  `gemini_endpoint.py` that was already here)
- `frontend/` — the React application source
- `memory/` — the knowledge base (PRD, audits, product records)
- `SOURCES.md` — backup provenance: full-source readable archive, ZIP
  archive, and Google Drive backup (2026-08-25)

## Backup note (2026-08-25, kept as history)

The AI Course Hub for NextXus University (nextxus.help): Xavier the Teacher
and 54+ courses. React + FastAPI, with text-to-speech, Emery auth, and the
course system. Backed up 2026-08-25.

Deploy: backend FastAPI to Render.com; frontend React build to static hosting.

Part of the [NextXus Federation](https://keywebco.github.io).
