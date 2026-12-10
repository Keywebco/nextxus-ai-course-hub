# UNIVERSITY COMBINE — MERGE RECORD
December 1, 2026

## Authorization

Roger Keyserling, Dec 1, 2026: "Combine those two repositories, the
private university and the other one. There's no reason that we cannot
have a huge system." General principle the same day: any separate
repository that relates to one of the six primaries will be absorbed by
that primary, adapted in the most intelligent manner. The University
combine is the first application.

## Direction chosen — and why

`Keywebco/nextxus-ai-course-hub` stays the home and the public face;
`Keywebco/Private-University` is absorbed into it at the same relative
paths. Why this direction and not the reverse:
- The course hub is the live public University (GitHub Pages, free, at
  next-xus.net/nextxus-ai-course-hub/; Render static service
  nxs-ai-course-hub; 6 foundational courses and 12 training tracks
  verified live).
- Private-University's own README calls it "the private build repo for
  the NextXus University system". The build repo is the workshop; the
  hub is the University the world sees.
- Same-path absorption preserves every code and document reference
  (backend imports, frontend paths, doc links). Nothing is reorganized
  for its own sake.
- The hub's live portal (`index.html`, `training/`, `static/`,
  `backend/gemini_endpoint.py`) is untouched by this merge, so the
  public site keeps working exactly as it did.

## What was merged

Everything text from Private-University, at the same relative paths,
except the exclusions below. Counts from the staging log
(`logs/chunk-A.log`, `logs/chunk-B.log`, `logs/chunk-C.log`):
- Root documents: Scholar identity and status, Agent Zero integration,
  active collaboration, content integration, weekly blog system, podcast
  distribution, federation briefing and directory, code quality tracker,
  test result — plus the build repo's own README, kept as
  `PRIVATE-UNIVERSITY-README.md`, and its `.gitignore`.
- `backend/` — the full FastAPI application (server, federation
  protocol, course builders, routes, services, scripts, tests, config,
  data artifacts). Stored, not deployed.
- `frontend/` — the React application source (App, components including
  the `ui/` set, data, hooks, lib), the published guides and labs, and
  the public HTML pages.
- `memory/` — PRD, course audit, ethical AI track, Gumroad product
  records (two files redacted, see below).
- `tests/`, `test_reports/` — the test records.
- New files written for the combine: this record, and the rewritten
  `README.md` describing the combined system.

## What was NOT carried over — and why

- `API_KEYS_BACKUP.md` — holds a live Gumroad webhook secret. Stays in
  the private repo. FLAGGED: the secret is exposed in Private-University
  history and must be rotated (see Grok's Monday review, decision 1:
  replace exposed keys). Never merged into a public repo.
- `memory/GUMROAD_LISTINGS_PLAINTEXT.txt` and
  `memory/GUMROAD_PRODUCTS_DEFINITIVE.md` — carried over REDACTED: both
  carried the same Gumroad webhook secret inside a webhook URL. The
  secret value was replaced with `[REDACTED]`; the listings data is
  otherwise intact. The same rotation flag applies.
- `backend/.env`, `frontend/.env` — environment-specific files (local
  Mongo defaults; a stale Emergent preview URL). Not secrets in any live
  sense, but environment files do not belong in a merge. The hub gets
  its own environment when the backend is deployed.
- `.emergent/` — Emergent build-tool internals, not University content.
- `.gitconfig` — machine-specific git config.
- Binary files (the MCP push path cannot carry binaries; they stay in
  the private repo until another path carries them):
  - `frontend/public/scholar-avatar.jpg` (208,706 bytes)
  - `frontend/public/radio-spot-xavier.mp3` (1,005,600 bytes)
  - `frontend/public/personas/*.jpg` (10 portraits, 190–898 KB each)
  The identity document already points at the avatar's hosted copy, so
  it stays valid without the file.

## How it was executed

- Staged in the workspace first, then pushed in one operation to branch
  `pontus/university-combine` in `Keywebco/nextxus-ai-course-hub`, and
  opened as a draft pull request for Grok's review. Merging waits on
  Roger's word, as always.
- No workflow files touched. No Render config touched. No money spent.
- No file in the hub was overwritten except `README.md` (rewritten to
  describe the combined system; its verified facts are preserved) — the
  portal, the training tracks, the static assets, and the Gemini
  endpoint are byte-identical.

## Verification

- Every downloaded file was checked byte-for-byte against its GitHub
  size before staging (see the chunk logs; the only size differences
  are the two redacted Gumroad files, shorter by exactly the redacted
  secret).
- The staged tree was scanned for secret patterns before pushing; none
  found (the only `*_KEY` / `*_SECRET` strings left are environment
  variable *names* in code, e.g. `GEMINI_API_KEY`, with no values).
- The live University was checked before the merge (baseline: loads).
  After the PR merges and Render deploys, the live site must be checked
  again — the portal, a training track, and the Scholar pages — before
  anything is called done.

## Retirement of Private-University — NOT done yet

Private-University is NOT retired in this merge. Retirement happens
only after the merged version is proven working and live: the PR
merged, Render deployed, the live site verified. Then the retirement
is: a notice in Private-University's README pointing at the combined
University, and archiving the repo (reversible; the history is kept).
Deletion is never the plan — the Federation never deletes a record.
Retirement needs Roger's word at that point.

## What still needs hands

- Roger's word to merge the draft PR (after Grok's review).
- Grok's Render deploy of the merged hub, then a live check.
- Rotation of the exposed Gumroad webhook secret.
- A path for the binary files (avatar, portraits, radio spot) if they
  are to live in the public repo — browser upload or another tool, not
  the MCP push path.
- A decision on deploying the absorbed backend (stored, not deployed).
