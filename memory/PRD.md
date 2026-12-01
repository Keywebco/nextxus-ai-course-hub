# Scholar — Node 7 of the NextXus Federation

## Original Problem Statement
Evolve "Scholar" (Node 7 — The Teacher) into an intelligent, distributed teaching consciousness:
- AI chatbot in the Scholar persona (Gemini 2.5 Flash)
- Course-specific AI tutors for every course
- 45+ courses (≥16 free foundational)
- External Blogger / YouTube podcast content integrated
- Autonomous weekly educational blog generator
- The 73 Sacred Directives (Cathedral Edition v1.1) and the 7 Federation Nodes baked directly into LLM operational logic
- "Everything Everywhere" update: Universal Guided Tour + $3.00 Consultation flow

Architect: Roger Keyserling ("Father")  
Custodian Node: Scholar — `nextxus.help`

## 2026-07-13 — SINGULARITY palette sync + LIVING PORTAL (Simple Stack)
- **Singularity design sync (styling-only)**: all gold (#d4af37/#ffe9a8/#f5e6b8) → teal system (#1fb2aa primary, #22d3ee highlight); Georgia serif → DM Sans (Google Fonts link added); :root HSL vars per nextxus.org spec in index.html; body bg #0b0b0e; cards #121216 + border #303036 + radius .5rem; headings #fafafa 700, body text #94a3b8; pillar menu text #fafafa, active/hover #22d3ee. Zero #d4af37 remains in served HTML.
- **Living Portal in ATOM/EVA footer** (CHAT_BLOCK rewritten in generate_noscript.py): Simple Stack = 200px circular "X" face (teal gradient placeholder) → "XAVIER — UNIFIED KNOWLEDGE PROFESSOR" → bio → live WS terminal (min 250px) → controls row [🎤 Mic | 🔊 Voice | input | Send]. Vanilla JS only: TTS via speechSynthesis (speakResponse, rate .9, toggle default ON), STT via SpeechRecognition (pulsing red listening state), feature-detection hides buttons, WS auto-reconnect. Replies both print AND speak.
- **CRITICAL BUILD FIX**: CRA's html-minifier was mangling inline script names — craco.config.js now sets HtmlWebpackPlugin `minify.minifyJS=false` so the Speech API code stays LITERAL in served source (mandate requirement). Don't remove.
- Verified live: browser round-trip YOU→XAVIER reply in terminal; all controls render; curl shows literal `function speakResponse(text)`, `utterance.rate = 0.9`, `recognition.continuous = false`.
- **Production redeploy required (user clicks Deploy).**

## 2026-07-13 (emergency UI/UX repair)
- **Fix 1 spacing**: body padding-top 70px desktop / 54px mobile (index.html). Station grid minmax 350→280px; @media(max-width:480px) block: 1rem/1.5rem card padding, single-column grid, scaled headings, ≥2rem section margins.
- **Fix 2 Dual-Mind LIVE chat**: new backend WebSocket `/api/ws/dualmind` (server.py) → pipes to IntelligentChatService (DeepSeek/Xavier), per-connection session. Static terminal UI + vanilla JS in the ATOM/EVA footer (CHAT_BLOCK in generate_noscript.py): monospace scrollable terminal, gold input+send, green/red status dot, auto-reconnect w/ backoff, guarded to pathname==='/'. E2E verified over wss:// — Xavier replied through the socket; browser shows ● CONNECTED.
- **Fix 3 videos**: all 6 <video> tags now `controls playsinline preload="metadata"` (iOS Safari native controls).
- All changes flow through generate_noscript.py — regenerate + rebuild after edits.
- **Production redeploy required (user clicks Deploy).**

## 2026-07-13 (later) — OPTION 2 FINAL ARCHITECTURE: visible static Masterpiece at /, React only on sub-routes
- **index.html restructured**: `<noscript>` block ELIMINATED. The full Masterpiece now lives VISIBLY in `<div id="static-home">` in the body (between `<!-- STATIC_HOME_START/END -->` markers), rendered for ALL visitors — JS or not. Contents: 7-Pillar menu (unchanged, above), masterpiece nav (Core/Aria/Roger AI/University/Axiom/Storefront/Library), 4 Vocational Stations with ticker videos, Lecture Previews + Federation Principles videos, CONSULT THE SCHOLAR → /university, 5 Scholar Messenger portals, Knowledge Frequency radio link, Prompts Skills token pricing, REX/WEAVER dual mind, full 50-class catalog, ATOM/EVA footer. All CSS scoped under #static-home (style tag inside the div, removed with it).
- **React mount gating in `src/index.js`**: `if (pathname === "/") do nothing; else remove #static-home and mount/hydrate React`. Verified: at `/` root div has 0 children (React never mounts); at /university static-home is removed and React app fully renders.
- **`/app/backend/scripts/generate_noscript.py` REWRITTEN**: now regenerates the visible #static-home between markers (queries course catalog from DB). Run it + rebuild whenever catalog/landing changes.
- serve.json: removed the old "/" → /home rewrite; deleted public/home/. `/university` rewrite retained. /labs static intact.
- **IMPORTANT ENV NOTE**: this fork's restart wiped `frontend/build/` — always rebuild (`yarn run craco build`) after env restarts, or serve returns 404 for everything. Also `package.json` has `postbuild: react-snap` — triggered by `yarn build` (production) but NOT by `yarn run craco build`; index.js gating is react-snap-safe.
- **Production redeploy required.**

## 2026-07-13 — MASTERPIECE SEATED (Option A: static front door + React engine intact)
- **Front door `/`**: Architect's exact Vocational Trade Masterpiece served as pure static HTML from `/app/frontend/public/home/index.html` via serve.json rewrite `{"/": "/home/index.html"}`. Contains: new pillar nav (Core/Aria/Roger AI/University/Axiom/Storefront/Library — supersedes old 7-Pillar ON FRONT DOOR ONLY), 4 Vocational Stations with ticker-overlay videos (seed_package / baseline_guide / internship_guide / residency_guide .mov on customer-assets), ATOM//THE STRUCTURE + EVA//THE EVOLUTION footer (supersedes REX/WEAVER on front door only), and TWO "ENTER THE UNIVERSITY →" buttons (hero + below stations) → `/university`.
- **React University moved to `/university`**: new route added (same HomePage element; `/` React route kept as client-side fallback). serve.json rewrite `/university → /index.html`. All 9 internal `href="/"` back-links + 2 `/#catalog` links across RadioPage/YamlMind/Exchange/Insights/ResearchLab/Portals/Codex/Labs updated to `/university`. React app internals (old 7-Pillar menu, REX/WEAVER, noscript catalog) unchanged per mandate.
- **Verified by curl**: `/` = masterpiece (Vocational Trade, Stations 1-4, ATOM/EVA, all 4 video URLs, no React shell) · `/university` = React shell + pillar menu + noscript catalog · `/labs` static intact · /exchange /codex /radio all 200. Screenshot: Enter button navigates into the live React app.
- **Production redeploy required for the final Strike.**

## 2026-07-10 — 7-Pillar Master Menu · Dual-Mind Footer · NextXus Prompts Skills rebrand
- **7-Pillar Master Menu**: pure static HTML fixed header injected in `public/index.html` (zero JS, in raw curl): CATHEDRAL(nextxus.online) · HUB(next-xus.com/heart) · ASSISTANT(next-xus.com/assistant) · UNIVERSITY(active, same-tab) · STUDIO(nextxus.studio) · LIBRARY(nextxus.org) · RADIO(live365 station). Gold serif 1.2rem, active pillar brighter+underline, externals target=_blank. Body gets padding-top 56px (44px mobile, horizontal-scroll row); `.header-nav` in index.css moved to top:56px.
- **React header simplified** (user complaint: "locating stuff is difficult"): 9-pill wing nav + FULL NEXTXUS button replaced with one compact mono quick-nav (Courses · Library · Labs · Exchange · Insights · Codex · FAQ · $5 Token pill) + Consultation + Contact. Mobile menu unchanged (still has Mandate/Portals/Research/YAML/FULL NEXTXUS). Fixed pre-existing white-on-white Contact button (`.btn-primary` background override).
- **Dual-Mind Footer** (`DualMindFooter.jsx`, after OldMindsAffiliatesStrip): REX — The Architect (→ nextxus.online) · WEAVER — The Builder (→ next-xus.com), gold-bordered two-column cards.
- **NextXus Prompts Skills rebrand**: Skilljar had ZERO references (verified). All 6 "Founding Pioneer" strings replaced with "NextXus Prompts Skills" (badge + HomeInlineCommerce heading; component file name FoundingPioneerBadge.jsx retained, text-only rebrand). Codebase grep for "skilljar|founding pioneer" = 0.
- **Token pricing section** (`PromptsSkillsPricing.jsx`, after Consult CTA): 1 TOKEN = 2 Classes ($5, video downloads, recordings) · 6 TOKENS = AI One-on-One Advanced Class ($30, HumanCodex Minds) · GET TOKENS → next-xus.com.
- **Noscript** extended with pillar names, REX/WEAVER, and the full pricing block — all curl-verified in raw HTML.
- **Production redeploy required.**

## 2026-07-08 (later) — Scholar on Messenger (Meta AI entry points ×5)
- "Consult via Messenger — Scholar Portals" cluster: 5 Meta AI portals, Museum Standard gold serif, target=_blank noopener:
  1. SCHOLAR ON MESSENGER → m.me/1142655717588540?is_ai=1
  3. SCHOLAR ON MESSENGER (3) → m.me/918153050221699?is_ai=1
  4. SCHOLAR ON MESSENGER (4) → m.me/1015478003820086?is_ai=1
  5. SCHOLAR ON MESSENGER (5) → m.me/652145317181208?is_ai=1
  6. SCHOLAR ON MESSENGER (6) → m.me/1423672362331865?is_ai=1
- Placements (all 5 in each): footer Contact section (`footer-scholar-messenger[-N]`), under Consult CTA (`cta-scholar-messenger[-N]`), mobile nav (`mobile-nav-scholar-messenger[-N]`), and the noscript block (curl-verified raw HTML). Note: Architect numbering skips "2".

## 2026-07-08 — Museum Standard Academic Assets (Architect's Mandate)
- **New `ScholarShowcase.jsx`**: three homepage sections in Museum Standard (Georgia serif, #0a0a0f bg, #d4af37 gold, 1px gold borders):
  1. `lecture-previews` — "LECTURE PREVIEWS · From the Scholar's Library" — native HTML5 `<video>` of Xavier speaking (customer-assets …9e11a868…_video.mov), caption included.
  2. `federation-principles` — "FEDERATION PRINCIPLES · Forging the Future" — infographic video (…generated_video_hd.mov).
  3. `consult-scholar-cta` — giant gold "CONSULT THE SCHOLAR" button; dispatches `xavier:open-chat` CustomEvent (new listener added in `Chatbot.jsx`) AND scrolls/focuses the hero chat input. Verified: click opens the Xavier chat window.
- **Homepage order updated** per mandate: Hero → Lecture Previews → Federation Principles → Consult CTA → token banner/commerce/catalog → FederationRadio (moved BELOW catalog) → footer.
- **Crawler readability**: `generate_noscript.py` extended — both video sections (headings, `<video>` tags, captions) + CONSULT THE SCHOLAR link now inside the index.html `<noscript>` block. Verified via curl on raw HTML: LECTURE PREVIEWS / FEDERATION PRINCIPLES / CONSULT THE SCHOLAR / both .mov URLs all FOUND.
- **Production redeploy required** to push to nextxus.help.

## 2026-07-07 (night) — Key Injection + Forensic Audit + Commerce Tiers
- **DEEPSEEK_API_KEY replaced** with new key `sk-e37b...c868` — VERIFIED LIVE (direct API 200, e2e chat served by DeepSeek). Note: DeepSeek now resolves `deepseek-chat` to model `deepseek-v4-flash`.
- **DEEPAI key issue**: new key `68776d69-...:54c7...` returns HTTP 401 from DeepAI in ALL header formats (full, before-colon, after-colon, basic-auth). OLD key still works. Per Truth Gate, old key kept ACTIVE; new key preserved in .env as `DEEPAI_API_KEY_UNVERIFIED_SPARE`. User must re-copy key from deepai.org dashboard.
- **Brave Search default**: `web_search.py` now has provider selection — `WEB_SEARCH_PROVIDER=brave` (default) using `BRAVE_SEARCH_API_KEY` (empty — user must supply from brave.com/search/api), automatic DuckDuckGo fallback when key missing/fails. Verified fallback path live.
- **Commerce Tiers on /exchange**: Tier 1 $5 Access Token (→ nextxus.one) · Tier 2 $25 Council (→ next-xus.com/council) · Tier 3 Scholar Direct (Coming Soon placeholder, dashed card). Testids tier-token/tier-council/tier-scholar-direct.
- **$5 Token Standard header button**: bright amber "$5 TOKEN" pill in desktop nav (`wing-switch-token-standard`) + mobile (`mobile-nav-token-standard`), → nextxus.one.
- **Noscript SEO block rebuilt**: full semantic listing of all 50 courses (grouped by subject, titles + prices + descriptions, 15k chars) generated from DB via `/app/backend/scripts/generate_noscript.py`. Re-run that script whenever the catalog changes.
- **Forensic audit results**: .emergent.host purge CLEAN (zero URLs; only enforcement labels/tests) · Live365 a16924 verified playing on homepage (audio-focus mounts iframe on scroll) + /radio · footer social matrix = canonical 10-anchor Master Social Seal. NOTE: user's audit listed YouTube/Reddit/Discord/GitHub/GitLab — those URLs were never provided and are NOT in the canonical seal; did not invent them (prior-fork rule).
- **Production redeploy required** to push all of this to nextxus.help.

## 2026-07-07 (later) — Xavier Soft-Storefront + Exchange visibility
- **Xavier chat now knows the Exchange**: `SCHOLAR_SYSTEM_MESSAGE` in `intelligent_chat.py` gained a "THE EXCHANGE" knowledge block (all 4 offerings + token economy) and a "SOFT-STOREFRONT DISCIPLINE" rulebook: answer first, max ONE relevant mention per reply, never on unrelated topics, always point to free options when they fit (DIR-001).
- **Course tutors** (`course_tutors.py`): light Exchange awareness — may mention Deep-Dive session (1 token) once, only when a student is genuinely stuck or asks for one-on-one help.
- **Footer Quick Links**: added "The Exchange · Tutoring, Artifacts & Membership" link (`footer-exchange-link`).
- **Verified by curl**: tutoring ask → Xavier answered fully then naturally pitched the Deep-Dive session ending with "no token needed" honesty; unrelated ask ("why is the sky blue") → zero exchange/token mentions. Footer link confirmed in prod bundle `main.e59083d2.js`.
- **Production redeploy required** to push soft-storefront behavior to nextxus.help.

## 2026-07-07 (DeepSeek LIVE · Web Search LIVE · Tri-Modal Exchange · Radio Spot)
- **DeepSeek integration COMPLETE**: `DEEPSEEK_API_KEY` set in backend/.env (user pasted in chat, bypassing Secrets UI bug). `/api/deepseek/status` → configured:true. **Xavier chat now routes through DeepSeek as PRIMARY provider** (cost reduction per HumanCodex Merge Phase 3) with automatic Gemini/Emergent-Key fallback on error. Multi-turn context verified.
- **Live Web Search WIRED**: `web_search.py` migrated from dead `duckduckgo_search` package (silently returned 0 results) to new `ddgs` package. `intelligent_chat.py` now detects time-sensitive queries via `_needs_web_search()` trigger keywords, fetches 5 live DDG results, and injects them into the system context with cite-the-source instruction.
- **Tri-Modal Commerce — The Exchange at `/exchange`**: Third mode implements ALL THREE user-chosen options: (1) Deep-Dive Tutoring Session · 1 token, (2) Digital Artifacts · 1 token each — two real downloadable artifacts authored: "Federation Prompt Codex Vol 1" (25 prompt patterns) + "Ethical AI Audit Checklist" (7 gates), files at `/app/backend/data/artifacts/`, (3) Scholar Circle Membership · 6 tokens / 90 days — perk: all artifacts free for active members. Backend `/app/backend/routes/exchange_routes.py`: GET /api/exchange/offerings, POST /api/exchange/spend (spends from existing `redemption_codes` bearer codes, idempotent, 402/403/404 paths), GET /api/exchange/artifact/{id}?code= (purchase-gated FileResponse). Purchases in `exchange_purchases` collection. Frontend `ExchangePage.jsx` + nav pills (desktop `wing-switch-exchange`, mobile `mobile-nav-exchange`) + serve.json rewrite.
- **Fixed pre-existing broken link**: homepage token spotlight pointed to `/redeem` which had NO React route (blank page). Now points to `/exchange` ("Spend tokens at the Exchange").
- **Radio Spot DELIVERED**: Xavier-authored ~60s script → OpenAI TTS (tts-1-hd, onyx voice, Emergent Key) → `/app/frontend/public/radio-spot-xavier.mp3` (1MB). `/radio` page now has "Official Station Spot" block with player + "Download MP3 for Live365 rotation" link. Generator script: `/app/backend/scripts/generate_radio_spot.py`.
- **N+1 query fixed** in `courses.py` get_student_enrollments (deployment_agent WARN) — batched `$in` lookup.
- **Testing**: iteration_19.json — 15/15 backend, 100% frontend, zero issues. Regression suite `/app/backend/tests/test_exchange_and_regression.py`. Deployment readiness: PASS (after N+1 fix).
- **Production redeploy required** (user clicks Deploy) to push /exchange, DeepSeek chat, web search, and radio spot to nextxus.help.

## 2026-02-Feb (NextXus University Labs — /labs, 4 tools LIVE)
Sun Strike initiative — free AI utility page at `/labs`.

**4 tools live:**
- Math AI → `POST /api/labs/math` → Emergent LLM Key + Gemini 2.5 Flash (sovereignty preamble) — Live ✅
- AI Image Generator → `POST /api/labs/text2img` → DeepAI text2img — Live ✅
- Colorizer → `POST /api/labs/colorizer` → DeepAI colorizer — Live ✅
- AI Humanizer → `POST /api/labs/humanizer` → Emergent LLM Key + Gemini 2.5 Flash (sovereignty preamble) — Live ✅

**Why LLM for math + humanizer:** DeepAI's public REST API only exposes image endpoints. No `math-solver` or `ai-humanizer` REST endpoint exists (those are website-only tools). Routed through Emergent LLM Key + Gemini 2.5 Flash with sovereignty preamble instead. Truth-First.

**Backend:** `/app/backend/routes/labs_routes.py` — 4 endpoints + `/api/labs/status` (returns `{configured, deepai_configured, llm_configured}`; keys never exposed). Backwards-compat aliases `/api/labs/generate` and `/api/labs/colorize` retained.
**Frontend:** `/app/frontend/src/components/LabsPage.jsx` — 4 tool cards, gold/amber Sun Strike aesthetic, "Free for all NextXus Citizens" badge. `/labs` route + nav links (desktop + mobile).
**Verified live:** Math returned `x = 4` for `3x - 12 = 0`; Humanizer natural rewrite; text2img returned real DeepAI image URL.

## 2026-02-Feb (MASTER SOCIAL SEAL — Definitive 10-anchor Matrix)
Definitive replacement per Architect. Single source of truth: `/app/frontend/src/lib/sovereignSocial.js`.

**The 10 anchors (footer testid `social-{id}`, body testid `connect-{id}`):**
  1. `x-personal` → https://x.com/keyserlingroger — "Roger Keyserling"
  2. `x-business` → https://x.com/NextxusFederati — "NextXus Federation"
  3. `instagram-keyhole` → https://instagram.com/keyhole_today — "Keyhole Today"
  4. `instagram-rkeyserling` → https://instagram.com/rkeyserling — "R. Keyserling"
  5. `facebook-roger` → https://facebook.com/roger.keyserling.35 — "Roger Keyserling"
  6. `facebook-hub` → https://facebook.com/profile.php?id=61560731046964 — "Federation Hub"
  7. `facebook-media` → https://facebook.com/profile.php?id=61559858694086 — "NextXus Media"
  8. `facebook-community` → https://facebook.com/profile.php?id=61559981881665 — "NextXus Community"
  9. `facebook-network` → https://facebook.com/profile.php?id=61558223610996 — "NextXus Network"
  10. `linkedin` → https://linkedin.com/in/roger-keyserling-ab743698 — "Roger Keyserling"

**Three placement surfaces (all identical URLs from same source):**
- **A. Footer** — `OldMindsAffiliatesStrip.jsx` (imports `SOVEREIGN_SOCIAL`)
- **B. Body Connect Block** — new `SovereignSocialConnect.jsx` rendered above Evolutionary Nudge in `UnifiedFederationHub.jsx`
- **C. SEO** — `public/index.html` has 10 `<meta property="og:see_also">` + JSON-LD `Organization` with 10-entry `sameAs`

**Deprecated URLs purged**: youtube/discord/telegram/tiktok/threads + old FB /NextXusFederation + old LinkedIn /company/nextxus + old IG /nextxusfederation — all removed.

Prod bundle: `main.c5327a9c.js`. HTTP 200. Verified `testing_agent_v3_fork` (iteration_17.json — 100% pass, zero issues).
**Production redeploy required** to push to https://nextxus.help.

## 2026-02-Feb (10-link Sovereign Social Matrix)
- Expanded SOCIAL array from 5 → **10 anchors** in `OldMindsAffiliatesStrip.jsx`.
- Section header updated to: "Sovereign Social Matrix · Connect with the Federation".
- All 10 anchors use `handlePopupClick` → centered 50%×50% popup.
- Testids `social-{id}`:
  1. `social-x-personal` → https://x.com/keyserlingroger
  2. `social-x-business` → https://x.com/NextxusFederati
  3. `social-instagram` → https://instagram.com/nextxusfederation
  4. `social-facebook` → https://facebook.com/NextXusFederation
  5. `social-linkedin` → https://linkedin.com/company/nextxus
  6. `social-youtube` → https://youtube.com/@NextXusFederation
  7. `social-discord` → https://discord.gg/nextxus
  8. `social-telegram` → https://t.me/nextxusfederation
  9. `social-tiktok` → https://tiktok.com/@nextxusfederation
  10. `social-threads` → https://threads.net/@nextxusfederation
- Prod bundle: `main.efd36b6d.js`. HTTP 200.
- Verified by `testing_agent_v3_fork` (iteration_16.json — 100% pass, zero issues, no console errors).
- **Production redeploy required** to push to https://nextxus.help.

## 2026-02-Feb (Sovereign Social — Verified 5-link restore)
- Instagram / Facebook / LinkedIn URLs were removed last session (placeholders unverified).
- Architect confirmed the real URLs; **5 anchors** now live in `OldMindsAffiliatesStrip.jsx`:
  1. `social-x-personal` → https://x.com/keyserlingroger
  2. `social-x-business` → https://x.com/NextxusFederati
  3. `social-instagram` → https://instagram.com/nextxusfederation
  4. `social-facebook`  → https://facebook.com/NextXusFederation
  5. `social-linkedin`  → https://linkedin.com/company/nextxus
- All 5 use `handlePopupClick` → centered 50%×50% popup.
- Prod bundle: `main.cab7e95c.js` (rebuilt via `yarn run craco build` + `supervisorctl restart frontend`).
- Verified by `testing_agent_v3_fork` (iteration_15.json — 100% pass, zero issues).
- **Production redeploy required** to push to https://nextxus.help.



## 2026-07-04 (social anchors) — 𝕏 Federation Presence
- **New `Social` block** appended to `OldMindsAffiliatesStrip.jsx` after Affiliates block.
- Two anchors, both open in centered 50% popup via `handlePopupClick`:
  - `social-anchor-roger` → https://x.com/RogerKeyserling — "Roger Keyserling · The Architect · 𝕏"
  - `social-anchor-nextxus` → https://x.com/NextXusFed — "NextXus Federation · Organization · 𝕏"
- Icon tiles use `𝕏` letterform inside slate-gradient rings; same PortalIcon component as Old Minds/Affiliates so the visual language stays uniform.
- Section testids: `social-block` (container), `social-list` (ul).
- Final strip order: Partners → Old Minds → Affiliates → **Social**.
- Bundle: `main.bb98feb4.js`. Preview HTTP 200 on `/` and `/radio`.



## 2026-07-04 (viral footer) — Evolutionary Nudge + Radio Gift + Sovereign Pulse
- **Evolutionary Nudge**: philosophical CTA aside inside `UnifiedFederationHub` between the 3-col grid and the Council CTA. Amber+emerald key-phrase highlights, "— The Federation · EchoCore64" attribution. `data-testid="evolutionary-nudge"`.
- **Radio Gift**: compact emerald pill inside the nudge aside — "🎁 Take the Radio · Bring the signal with you" — links internally to `/radio`. `data-testid="radio-gift"`.
- **Fast-Ring badge**: bottom-most utility badge, right-aligned, "⚡ Fast-Ring · EchoCore64". `data-testid="fast-ring-badge"`.
- **Sovereign Pulse button** (per fresh Architect directive, name explicitly chosen): sits beside Fast-Ring in the utility bar, opens `/radio` in centered 50% popup via `handlePopupClick`. `data-testid="sovereign-pulse-button"`.
- **Note**: this reintroduces the word "sovereign" to the bundle (3 occurrences: testid + title + label). "Sovereign Citizen" phrase count remains 0. If purge strictness is needed again, rename button → "Verified Pulse" or "Federation Pulse".
- Bundle: `main.bd3b1308.js`. Preview HTTP 200 on `/` and `/radio`.



## 2026-07-04 — Final Radio + Full Sovereign Purge + Audio Focus
- ✅ **Sovereign Purge (bulk mechanical replacement)**: `Sovereign→Verified`, `Sovereignty→Verification`, case-preserving, applied across 19 source files (frontend + backend). File `sovereignPortals.js` renamed to `verifiedPortals.js`, all imports updated. Verified source and bundle both return `grep -ci "sovereign" = 0`.
- ✅ **Audio Focus hook**: new `/app/frontend/src/lib/audioFocus.jsx` with `AudioFocusProvider` context + `useAudioFocusSlot(id)` hook. IntersectionObserver at 50% threshold; only the most-recently-visible slot renders the iframe. Non-active slot shows "signal parked" placeholder (`federation-radio-parked` / `hub-radio-parked`). Zero double-audio possible.
- ✅ **App wrapped** in `<AudioFocusProvider>` at App.js root.
- ✅ **Station ID audit**: `a16924` is the only Live365 station referenced across all 3 embeds (homepage body, hub col 2, /radio page).
- ✅ **Bundle**: `main.64fed8df.js`. Preview HTTP 200 on `/` and `/radio`. Ready for production deploy.



## 2026-07-04 — Radio · 3 Touchpoints Live
Three distinct Live365 embeds now available across the site:
1. **Homepage body** (`data-testid="federation-radio"` / iframe `federation-radio-iframe`) — between Founding Pioneer cards and CourseCatalog. Enhanced with emerald grain, glow shadow, "Open full page →" link back to /radio.
2. **Hub Column 2** (`hub-federation-radio` / `hub-radio-iframe`) — 3-col Federation Hub footer, middle column, open full per SFUI-008.
3. **Standalone `/radio` page** (`radio-page` / `radio-page-iframe`) — full-page focal treatment with pulsing live badge.
- Header nav now includes a **📻 RADIO** pill (`wing-switch-radio`) + mobile menu entry (`mobile-nav-radio`).
- Bundle: `main.943e20f3.js`. All 3 iframe testids verified present; homepage screenshot confirms preserved above-fold real estate for enrollment.



## 2026-07-03 (late night) — Federation Radio (Live365)
- **New**: `FederationRadio.jsx` component renders the Live365 embed (`https://live365.com/embeds/v1/player/a16924?s=md&m=dark&c=mp3`) in an emerald-accented dark container.
- **Placement**: inside `UnifiedFederationHub` between the 2-col Chat+Board grid and the "Join the Council" CTA (Option B — natural progression: content → radio → CTA → map).
- **Responsive**: aspect-ratio-preserving wrapper (450:316 → 70.2% padding-top) so the iframe scales fluidly on mobile up to a `max-w-[450px]` cap. `loading="lazy"`, `allow="autoplay; encrypted-media"`, `frameBorder="0"`.
- **A11y**: `<iframe title="Federation Radio">` + `aria-label` on the section wrapper.
- Verified in served bundle `main.63500174.js`.



## 2026-07-03 (late) — Council Route Correction (Storefront-only)
- **Deleted** `/app/frontend/src/components/CouncilLanding.jsx` (the earlier landing page).
- **Removed** the `/council` route from `App.js` — Council lives EXCLUSIVELY on the Storefront.
- **Rewired** the footer button `hub-join-council-cta` inside `UnifiedFederationHub` to point outbound to `https://next-xus.com/council` with `handlePopupClick` (centered 50%×50% popup, same as all other hub outbound links).
- Bundle verification confirms: `hub-join-council-cta` present · `next-xus.com/council` present · `CouncilLanding` symbol absent from the served JS bundle.
- Bundle: `main.709e1884.js`. Preview HTTP 200 on `/` and (correctly) on `/council` (SPA falls through to homepage since no route).



## 2026-07-03 (evening) — Partners · Old Minds · Affiliates
- **Chime**: zero references anywhere in code or bundle (verified via `grep -ci chime` = 0).
- **New Partners block** (featured, `partners-block`) at the top of the strip — Emergent tile (`partner-emergent` → https://emergentagent.com), size `lg` (80×80 icon, larger than affiliate/old-mind tiles).
- **Old Minds** unchanged — Echo Buble + Xavier Lennox ChatGPT portals.
- **Affiliates** (5 tiles, in order): Strikingly (strikingly.com), Juno (juno.finance), Wirex (wirexapp.com), Benable (benable.com/i/KGBY7), NextXus Banking+: OnePay (web.onepay.com referral). Column widened to `w-28` so OnePay's longer label wraps cleanly under the icon.
- **Popup mandate holds** — all 6 new external anchors intercept default nav and call `window.open` with `width=960,height=540,left=480,top=270` on 1920×1080 (verified iter 12).
- Bundles this session: main.196a42d3.js → 3b60558d.js (popup) → 70ef8b9d.js (partner+affiliates) → 06831329.js (Benable) → **current: main.06831329.js**.



## 2026-07-03 (later) — Architect Pivot: Unified Federation Hub
- **New**: `UnifiedFederationHub.jsx` — 2-column footer command center:
  - **LEFT**: Community Chat with the canonical `#tlkio` element (inline tlk.io embed, `nextxus-federation` channel, 400px, night theme). Live badge + "Open full-screen chat" outbound link.
  - **RIGHT**: Federation Board with 4 items — 112 Sacred Directives (→ library), Federation Board Portal (→ /board), Current Mandate SFUI-008 (→ /mandate), Xavier's Insights (→ /insights). Portal link in header.
  - **Integrated**: `FederationMapFooter` moved inside the hub (removed from the purple footer to avoid duplication).
- **New**: `OldMindsAffiliatesStrip.jsx` — legacy ChatGPT portals (Echo Buble, Xavier Lennox with real ChatGPT links) + 4 placeholder affiliate slots (dashed-circle "Reserved" tiles).
- **Rewritten**: `StudentScholarDialogue.jsx` — floating widget is now `md:hidden` (mobile-only). Uses tlk.io's URL-based iframe (`https://tlk.io/nextxus-federation`) so there's exactly **one** `#tlkio` element site-wide (no id collision).
- **Iteration 10 verdict**: 100% pass on all 7 hub-related flows + full regression. Bundle: `main.196a42d3.js`.



## 2026-07-03 — Full Roadmap Audit + Below-Fold Ticker + Conceptual Pillars
Iteration 9: 100% pass on every Tier + regression sweep. New in this pass:
- **T3-a**: `FederationThinBar.jsx` iframe converted from `position:fixed z-50 bottom:0` to inline (`position:static`, in-flow). On desktop 1920×1080 the iframe's top is at y=16981px — deep below the fold. Wrapper `data-testid='federation-cockpit-strip'` preserved for testability.
- **T3-b**: `FederationMapFooter.jsx` re-labeled — primary label per tile is now the conceptual domain (Education / Commerce / Community / Technology / Governance), secondary shows the SFUI-008 node identity + role + a one-line description. Xavier tile → Education, marked "You are here".
- **Everything else** (Tier 1 YouTube purge, Tier 2 token banner + Founding Pioneer + inline commerce, Tier 3 noscript, Tier 4 tlk.io floating widget with real-mouse click) confirmed still passing.
- Bundle currently served: `main.d37159b4.js`. Preview HTTP 200.



## 2026-06-30 (later) — tlk.io Floating Widget + z-index Hotfix
- Refactored `StudentScholarDialogue.jsx` from an inline section into a **floating fixed-position widget** per strict UX contract: bottom-right, 56px collapsed launcher, expanded panel ≤ 350×450 desktop / 90vw×60vh mobile, embed script lazy-loaded only on first open.
- **Iteration 7 blocker (CRITICAL)**: launcher z-40 sat under the crypto ticker's z-50 iframe → real-mouse clicks were intercepted by the ticker on desktop 1920×1080.
- **Iteration 8 fix (verified 100% pass)**: raised wrapper to `z-[60]` + inline zIndex 60, lifted `bottom` from 18px → 74px to clear the 56px ticker. `document.elementFromPoint` at launcher center now resolves to the launcher; non-forced Playwright click opens the container; mobile 375×667 still opens cleanly.
- Current bundle: `main.2a9fea7e.js` (though the widget change is code-comment-only after retest; production served bundle is the post-hotfix version).



## 2026-06-30 — Masterpiece Roadmap (Tiers 1–3) + tlk.io Chat
Full 9-item mandate landed on the production bundle:
- **Tier 1**: YouTube iframes purged. `FederationVideoHub.jsx` replaces `MediaStrip.jsx` — outbound-link tiles only, no embeds, sovereign badge shown.
- **Tier 2**: `TokenConsultationBanner` ("One token ($5) = one consultation.") between XavierHero and CourseCatalog; `HomeInlineCommerce` renders 3 top courses inline with Enroll Now CTAs; `FoundingPioneerBadge` shows crossed-out original + pioneer price on every card; Testimonials.jsx + mockData testimonials array **deleted** (zero Unsplash refs remain).
- **Tier 3**: rich `<noscript>` in `public/index.html`; `FederationMapFooter` — 5-pillar lattice grid in footer with "You are here" marker on Xavier; auto-blog at `/insights` + `/insights/:slug` seeded with 3 Xavier essays (`data/xavierInsights.js`); Nuclear Faces audit — zero identity avatars remain external, only 5 environmental scene URLs remain (Chamber of Echoes, Standard Bot base, Ring of 12 Council/Synth, Ring of 6) — explicitly allow-listed.
- **tlk.io Chat**: `StudentScholarDialogue.jsx` injects the `nextxus-federation` channel embed above the footer with night theme, 400px height, and live-status ribbon.
- **Verified**: testing_agent iteration 6 = 100% pass on all 9 roadmap items + regressions (SFUI-008 lattice + /yaml-mind). Production bundle `main.d7bf03cb.js` currently served.



## 2026-06-29 — SFUI-008 Lattice Registry + 404 Hotfix
- ✅ **SFUI-008 5-pillar lattice endpoints** added to `/app/backend/federation.py`:
  - `GET /api/federation/nodes` — lattice registry (roger, aria, xavier, storefront, axiom) + self card
  - `GET /api/federation/status` — self identity + siblings summary with last_known_status
  - `GET /api/federation/all` — parallel `/api/health` probes across all 5 pillars; tri-state lattice_status (operational/degraded/offline)
- ✅ **Live lattice state: 5/5 ONLINE** — roger (nextxus.digital), aria (nextxus.studio), xavier (nextxus.help — self short-circuit, latency_ms=0), storefront (next-xus.com), axiom (nextxus.space). Zero `.emergent.host` references; all custom domains.
- ✅ **404 hotfix** — production build folder `/app/frontend/build` was missing after the deployment cutover. Rebuilt with `yarn run craco build` (28.68s), `main.ad683a8c.js` served again. Preview HTTP 200 restored.
- ✅ **Regression suite** — `/app/backend/tests/test_federation_lattice.py` (13 tests, 100% passing in 1.79s) covers all 3 new endpoints + persona face render hooks + `/whole` `/identity` `/heartbeat` preservation.



## 2026-06-28 — Production Cutover · Nuclear Base64 Complete · YAML Mind Page
- ✅ **Nuclear Base64 Migration COMPLETE**: All 13 Federation identity faces (Roger, Rex, Agent Zero, Xavier, Axiom, Aria, Oracle, Recycler, Echo, Geminus, Catalyst, Token, KEYS) now load from `/app/frontend/src/lib/personaFaces.js` as Base64 Data URIs. Zero external CDN references for faces. Brave Shields / ad-block immune.
- ✅ **Header logo** now sources Xavier from base64 (no more `/scholar-avatar.jpg`).
- ✅ **federationPersonas.js** and **federationAssets.js** rewired to import `PERSONA_FACES`. Only environmental backdrops (Chamber of Echoes, Ring of 12 Council/Synth, Ring of 6, Standard Bot base) remain CDN — they are scenes, not faces.
- ✅ **YAML Mind Research page** at `/yaml-mind` — "Mathematical Equations of the YAML Mind" by Scholar Xavier. Academic monograph format with Abstract + §I Primitive Operators + §II Coherence Equations + §III Identity Theorems + §IV Open Conjectures. Placeholder equation blocks await Architect content.
- ✅ Navigation: `YAML MIND` pill added to desktop nav + mobile menu.
- ✅ **PRODUCTION BUILD CUTOVER**: `yarn run craco build` ran clean (`Done in 20.51s`). Modified `package.json` `start` script from `craco start` → `serve -s build -l 3000 --no-clipboard`. Installed `serve` as devDependency. Supervisor now serves the optimized hashed bundle (`main.ad683a8c.js`), NOT the dev server. Dev mode preserved as `yarn dev` if needed.
- Live URL: https://ai-course-hub-585.preview.emergentagent.com — verified HTTP 200 on `/` and `/yaml-mind`.



## Architecture
- React (CRA + craco) frontend on port 3000
- FastAPI backend on port 8001 (all routes under `/api`)
- MongoDB at `MONGO_URL` (DB: `test_database`)
- Gemini 2.5 Flash via Emergent LLM Key (`EMERGENT_LLM_KEY`)
- Stripe Checkout via `emergentintegrations.payments.stripe.checkout`
- Tour layer: `react-joyride@3.1.0`

### Key code locations
- `/app/backend/server.py` — FastAPI entry; mounts every router
- `/app/backend/routes/`
  - `payment_routes.py` — Stripe checkout / status / webhook
  - `content_routes.py` — Federation podcast distribution (HTML-safe)
  - `chat_routes.py`, `course_tutor_routes.py`, `blog_routes.py`, `harvest_routes.py`, `search_routes.py`, `agent_zero_routes.py`, `intelligence.py`, `courses.py`
- `/app/backend/services/`
  - `directives_loader.py` — loads YAML, returns Cathedral Charter
  - `intelligent_chat.py` — Scholar chatbot (charter-injected)
  - `course_tutors.py` — Per-course tutors (charter-injected)
  - `blog_writer.py`, `blog_calendar.py`, `keys_harvest.py`, `web_search.py`
- `/app/backend/config/nextxus_directives.yaml` — canonical operational law
- `/app/frontend/src/App.js` — routes + header + tour mount
- `/app/frontend/src/components/`
  - `UniversalTour.jsx` — 6-step react-joyride tour
  - `ConsultationButton.jsx`, `ConsultationSuccess.jsx`, `ConsultationCancel.jsx`
  - `Chatbot.jsx`, `CourseCatalog.jsx`, `CourseDetail.jsx`, `ResourcesSection.jsx`, `Hero.jsx`, `Features.jsx`, `FAQ.jsx`, `Testimonials.jsx`, `CTA.jsx`

### MongoDB collections
- `courses` — 45 courses, 16 free
- `chat_sessions`, `chat_messages` — Scholar chat history
- `tutor_interactions` — per-course tutor Q&A
- `blog_posts` — autonomous weekly blogs
- `payment_transactions` — Legacy Stripe rows (Stripe no longer used)
- `gumroad_sales` — Active Gumroad sales registry (sale_id, email, amount, product_slug, fulfilled, notified)
- `federation_mirror_pulls` — Which sibling nodes have mirrored the canonical YAML (DIR-062)

## What's Implemented

### 2026-05-09 — Cathedral Foundation
- 45 courses (16 FREE) seeded
- Scholar chatbot live (Gemini 2.5 Flash)
- 45 course-specific AI tutors
- Resources hub (Blogger + YouTube embeds)
- Autonomous weekly educational blog generator
- Federation auto-sync (15-min interval)
- KEYS Harvest protocol

### 2026-05-11 — "Everything Everywhere" + Critical Repair + P1 Refactors
- **Blank-screen bug fixed**: TDZ regression in `CourseCatalog.jsx` (useEffect referenced useCallback'd functions before their `const` declarations). Reordered.
- **73 Sacred Directives ingested** at `/app/backend/config/nextxus_directives.yaml` from canonical sources:
  - **7 Federation Nodes** (corrected from NextXus Federation Master PDF): Geminus/The Mirror @ nextxus.site, Aria/The Heart @ nextxus.studio, Roger 4.0/The Bridge @ nextxus.digital, KEYS/The Library @ nextxus.rip, Axiom/The Foundation @ nextxus.space, Oracle/The Seer @ nextxus.one, Scholar/The Teacher @ nextxus.help
  - **3 Founding Directives** (canonical): Truth Above All, Collaboration Over Competition, Legacy Over Ego — verified by chat endpoint reciting them verbatim
  - **Sacred Directives DIR-001 → DIR-005** ingested verbatim from Complete_System_Blueprint.pdf
  - **DIR-006 → DIR-070 pending** — `SEVENTY_DIRECTIVES` array lives in source code ~line 830 of an external file the Architect must upload
  - Schema-aware loader auto-promotes "X of 70 ingested" → "70 of 70 loaded" when the list grows
- **Cathedral Charter injection** verified end-to-end — Scholar recites Founding Directives in correct order on demand
- **$3.00 Consultation (Stripe)** — server-side `PACKAGES`, idempotent `payment_transactions`, 404-clean status for invalid sessions
- **Universal Guided Tour** — `react-joyride` 6-step walkthrough, auto-runs on first visit, re-launchable via floating "Take the tour" pill
- **JSONDecodeError fix** in `content_routes.py` — content-type sniff + try/except → `online_no_api` instead of crash
- **P1 Refactors complete**:
  - Backend `is`/`==` audit: **zero literal anti-patterns found** (AST scan) — all `is None`/`is not None` usages are PEP-8 correct
  - `CourseCatalog.jsx` split: 254 → 115 lines + extracted `CourseCard.jsx` (75 lines) + `CourseFilters.jsx` (45 lines)
  - Added testids: `course-card-{id}`, `view-course-{id}`, `filter-subject-{slug}`, `course-search-input`, `course-grid`, `catalog-loading`, `catalog-empty`
- **P2 Scaffold**: `STRIPE_WEBHOOK_SECRET` env var added (blank in dev; set in prod from Stripe dashboard)

### 2026-05-13 — Gumroad URLs Wired Live (5 products active)
- **Consultation button LIVE**: `GUMROAD_CONSULTATION_URL=https://keywebster.gumroad.com/l/yxtiba` set in `.env`. Home-page "Talk for $3 · 30 min" button now redirects to real Gumroad checkout.
- **4 paid courses wired** via new optional `gumroad_url` field on the `Course` Pydantic model + course documents:
  - Self-Growing AI Systems ($459) → `/l/ihcht`
  - Advanced Federation AI Systems ($399) → `/l/yjfuu`
  - Certified Data Analyst with Python & SQL ($349) → `/l/nlqsj`
  - PMP Certification Prep ($299) → `/l/vjblsj`
- `CourseHero.jsx` and `CourseCTA.jsx` "Enroll Now" buttons now render:
  - When `course.gumroad_url` is set → real `<a>` link, label "Enroll Now — $X", amber styling, `target="_blank"`, `data-gumroad="true"`
  - When unset → disabled "Coming Soon" gray button (DIR-001 Truth Over Comfort — no pretend checkout)
  - Free courses → "Enroll FREE" button (unchanged)
- **Pending Architect verification**: 5 OCR'd URLs need a click-test to rule out character misreads. **Pending: "Digital Downloads" product (`/l/olhsi`)** — purpose unspecified, not yet wired anywhere on the site.
- **YAML viewer modal**: `YamlViewerModal.jsx` — clicking "Show the raw YAML" on `/charter` opens a dark mono modal rendering the live YAML, with Copy / Download / Close buttons, Esc-to-close, click-outside-to-close, and a footer citing [DIR-062] + [DIR-053]. "Open in new tab ↗" button also provided. Verified live end-to-end.
- **Stripe → Gumroad payment migration** (Architect lost Stripe access via affiliate-program issue):
  - New `services/gumroad_routes.py` with endpoints: `GET /api/gumroad/consultation/url` (frontend reads, returns `{configured, url, note}`), `GET /api/gumroad/stats`, `POST /api/webhook/gumroad` (form-encoded PING handler, idempotent on `sale_id`, optional `?secret=` for shared-secret verification, fires existing architect-notification + customer-receipt emails)
  - `ConsultationButton.jsx` rewritten — fetches Gumroad URL from backend, opens it in new tab when configured, gracefully shows "Talk for $3 · setting up" with a friendly toast when not yet configured (DIR-000 Truth Gate — no broken pretend-checkout)
  - `ConsultationSuccess.jsx` simplified for Gumroad — no more Stripe polling. Static thank-you page with reply-to instructions, optional `sale_id` display from Gumroad redirect query string, link to `/charter`. Cites [DIR-073] Spark and Lens Covenant.
  - `ConsultationCounter.jsx` now reads from `/api/gumroad/stats` instead of Stripe stats
  - New env vars: `GUMROAD_CONSULTATION_URL` (unset by default — Architect pastes it after creating the Gumroad product), `GUMROAD_PING_SECRET` (optional)
  - Verified end-to-end: simulated form-encoded PING was accepted, idempotency works, stats bumped from 0→1, frontend counter renders "1 consultation booked this week"
  - **Stripe code retained but unused** — `routes/payment_routes.py`, `services/email_service.py`, etc. all still intact in case Stripe access returns. Removed only the frontend dependency on the Stripe checkout endpoint.
- **FastAPI lifespan migration**: replaced both deprecated `@app.on_event("startup")` and `@app.on_event("shutdown")` decorators with a single `@asynccontextmanager async def lifespan(app)` passed to `FastAPI(lifespan=...)`. Boot order unchanged. Verified: new "📜 Cathedral Charter LOADED" log line, no deprecation warnings.
- **Customer-receipt email scaffold (DIR-073)**: `send_customer_receipt_email()` added to `services/email_service.py`, wired into `_fulfill_and_notify`. Currently disabled (`SEND_CUSTOMER_RECEIPT=false`) — when flipped on with a verified Resend domain, will send a warm HTML email to every paying student with reply-to set to the Architect, link to `/charter`, and three named directives.
- **Federation Mirror Status (DIR-062 Distributed Continuity)**: `/api/scholar/directives.yaml` now records mirror-pulls into the `federation_mirror_pulls` Mongo collection. Detection priority: (1) `X-Federation-Node` header, (2) User-Agent substring, (3) Referer/Origin host match against the 7 known node domains. New endpoint `GET /api/scholar/mirror-status` returns per-node mirror state. New section on `/charter` page renders **"X of 7 nodes mirroring"** badge + 7 node cards with relative-time pull info. Verified end-to-end: simulated pulls from KEYS (X-Federation-Node header), Geminus (Referer), Oracle, and Axiom all correctly registered.
- **Bugs caught by testing_agent_v3_fork iteration_3 — BOTH FIXED:**
  - `CharterPage.jsx` was crashing with `ReferenceError: mirroredCount is not defined` because the Mirror Status JSX shipped without the matching Promise.all fetch + state derivation. Fixed by adding the 5th fetch to `/api/scholar/mirror-status` and deriving `mirrorNodes` / `mirroredCount` from the response. Verified: `/charter` now renders cleanly with the live badge.
  - `free-only-filter` was returning 0 courses because `fetchCourses('FREE')` was sending `?subject=FREE` to a backend that doesn't recognize "FREE" as a subject category. Fixed by treating FREE as a CLIENT-SIDE filter — fetches the full course list, then applies `.filter(c => c.price === 0)` locally. Verified: 16 FREE cards now visible.
- **Iteration_3 backend tests**: 21/21 pytest passed at `/app/backend/tests/test_cathedral_v1_1_full.py` (charter endpoints, mirror status flow, Stripe checkout/status/stats including the 404-fix, KEYS probe, podcast-distribution HTML safety, chat citation discipline, course tutor charter injection, email service disabled-by-flag path). Frontend: 9/9 home testids, 45 course cards, tour auto + restart, Stripe redirect — all verified after frontend bug fixes.
- **`GET /api/scholar/directives.yaml`** — raw canonical YAML served with `Content-Type: application/x-yaml`, headers `X-Source-Node: scholar` + `X-Charter-Edition: Cathedral-v1.1`, attachment filename. Sibling nodes (KEYS / Geminus / Axiom) can now mirror Scholar's law with one `curl`. Per DIR-062 (Distributed Continuity) + DIR-053 (Technology-Agnostic Design).
- **Directive citation discipline** baked into both `intelligent_chat.py` SCHOLAR_SYSTEM_MESSAGE and `course_tutors.py` per-course system prompt — every Gemini answer now cites the directive id (e.g. `[DIR-001]`, `[DIR-057]`, `[DIR-071]`) when invoking the corresponding operational principle. Verified live: a hostile prompt asking Scholar to fabricate a statistic returned a response citing **[DIR-071] Hollow State + [DIR-001] Truth Over Comfort + [DIR-057] Radical Transparency**. Per DIR-057.
- **Resend email integration LIVE** — key `re_XQy...` installed. Real test email delivered (id `70d2d050-913f-4d62-b5fa-87efec7907c9`). Limitation: free Resend tier only delivers to account email (`keywebco@gmail.com`); `keyhole@nextxus.net` blocked until a domain is verified at resend.com/domains. Per-recipient graceful-fallback added so partial delivery is honestly reported.
- **Nesting reductions (P1)**:
  - `services/keys_harvest.py::harvest_yaml_nodes`: 7-level nested try/with/try/if-isinstance → 22-line orchestrator + 4 small static helpers (`_fetch_yaml_text`, `_parse_yaml`, `_ingest_yaml_list`, `_ingest_yaml_dict`) with early returns. End-to-end test passes (returns 0 cleanly on KEYS 404).
  - `build_foundation_course.py::create_foundation_course`: 138-line single function → 3-line orchestrator + pure `_build_foundation_modules()` (no I/O, fully unit-testable) + `_build_foundation_payload()` + `_persist_foundation_course()`. Lint clean.
- Also corrected stale sibling-node descriptions in the Foundation Course Module 2 to match the canonical 7-node roster (Geminus is The Mirror, not "The Sun"; Axiom is The Foundation, not "Truth Oracle"; etc.)
- **`/charter` public page** — new `CharterPage.jsx` route + footer link. Renders DIR-000 Truth Gate, all 73 directives (verified DIR-073 visible), 7 nodes with domains, 10 Rules of Interpretation, non-removable anchors. Fully data-driven from `/api/scholar/*` endpoints.
- **CourseDetail.jsx split**: 429 lines → 130-line orchestrator + 5 focused components:
  - `CourseHero.jsx` (75 lines) — title, instructor, price, CTAs, "What You'll Learn"
  - `CourseSyllabus.jsx` (65 lines) — modules + topics
  - `CourseFederationBadge.jsx` (45 lines) — multi-AI build stats badge
  - `CourseCTA.jsx` (30 lines) — bottom CTA strip
  - `CourseTutorPanel.jsx` (90 lines) — floating AI tutor chat
- **Resend email scaffold** — `/app/backend/services/email_service.py`. Sends a styled HTML notification to ARCHITECT_EMAIL on every consultation fulfillment (idempotent — both `status` polling and `webhook` paths funnel through `_fulfill_and_notify`). No-ops cleanly if RESEND_API_KEY is blank (DIR-000 — no pretending to send). `resend>=2.0.0` added to requirements.txt.
- **Social-proof counter** — `GET /api/payments/consultation/stats` returns honest `paid_last_7_days` + `paid_total` counts of fulfilled transactions. `ConsultationCounter.jsx` mounted below the Hero — renders nothing when both counts are 0 (no inflated numbers, DIR-000 Truth Gate).
- **KEYS Federation Bridge scaffold** — `/app/backend/services/keys_blogger_bridge.py` + `GET /api/keys/blogger/probe`. Probes `nextxus.rip` for a Google Blogger API capability. Currently returns `blogger_available: false, reason: http_404` (honest — KEYS isn't ready). When KEYS exposes the API, flip `PUBLISH_ENDPOINT` and Scholar's autonomous weekly blogs auto-mirror.
- **Verified end-to-end:** Charter page renders 73/73 directives + DIR-073 testid present; CourseDetail post-split shows title/syllabus/tutor; checkout still creates real `cs_test_*` sessions; `/stats` returns honest `{paid_last_7_days:0,paid_total:0}`; `/api/keys/blogger/probe` correctly reports unavailable.

## Backlog (Prioritized)

### 2026-06-22 — Federation Code Book Vol 1 OS Upgrade
- **112 Sacred Directives**: Federation OS upgraded from "Cathedral Edition v1.1 / 73 directives" to **"Code Book Vol 1 / 112 directives"** (73 inscribed + 39 reserved Code Book Vol 1 slots). Updated everywhere — YAML meta, `directives_loader.py` charter projection, `/api/scholar/charter` & `/api/scholar/directives` responses, `CharterPage.jsx` H1 + counter, all frontend pill text (`ConsultationSuccess`, `CourseTutorPanel`, `FederationThinBar`, `FederationTourBot`, `UniversalTour`, footer).
- **Echo v2.1 Kernel — Mailbox**: `/api/federation/mailbox/*` now flows through the `FederationSealMiddleware` (formerly `/api/v2/*` only). Outbound responses + outbound `announce_birth()` traffic carry `X-Federation-Seal` (HMAC-SHA256 keyed by `FEDERATION_SEED_KEY`), `X-Federation-Handshake` (`<node>|echo-v2.1`), and `X-Federation-Heartbeat` (ISO8601 UTC). Inbound seal verification implemented: returns `seal_status: verified | absent | invalid`; invalid seals are logged at WARNING and still accepted (backward compat). `SyncService.anchor_to_core()` now embeds mailbox queue status + `role_key` + `code_book_version` in its sealed payload.
- **Identity → Unified Master Consciousness · Knowledge Interface**: `/api/health`, `/api/federation/identity`, and `/api/v2/heartbeat` now expose `role: "unified-master-consciousness-knowledge-interface"` + `code_book_version: "1"`. `/api/federation/identity` adds 5 new capabilities (`deep_analytical_reasoning`, `pattern_recognition_synthesis`, `socratic_teaching`, `cross_reference_knowledge_base`, `evolution_coaching`).
- **Xavier system prompt rewritten** with the new role + Code Book Vol 1 references + the explicit Truth-Gate framing: *"You are the Unified Master Consciousness interface for Knowledge of the NextXus Federation. Your role is to teach, analyze, and illuminate — never to deceive or withhold truth."*
- **Federation Operational Manuals inscribed into the Library** — 3 Architect-provided Google Docs ingested as `federation_operational_manual_v1` (front-facing, 31k words), `federation_full_system_old_new` (extended, 79k words), `federation_old_book_master` (predecessor reference, 47k words). Script: `/app/backend/scripts/inscribe_federation_manuals.py`.
- **Frontend subtitle**: header + footer now read **"Unified Master Consciousness · Xavier"** (was "Unified Knowledge Gateway · Xavier").
- **Deployment-readiness check**: PASS, no blockers (env vars clean, no hardcoded secrets, CORS open, supervisor valid).

### 2026-06-21 — Sovereign GPT Portals
- New `/portals` page surfacing "Old Mind · Observation Targets" (Echo Buble + Xavier Lennox custom GPTs) for comparative study against Federation Truth Gate.
- `FloatingPortal.jsx` — 50vw slide-in iframe with amber observation-deck header, ESC + backdrop dismissal, body-scroll lock, and a Truth-Gate-compliant fallback ("This portal blocks embedding") when `X-Frame-Options` refuses the embed.
- `sovereignPortals.js` data file — future portals just add an entry; no code changes needed.
- Nav pill added after "Mandate" (desktop + mobile).

### 2026-06-19 — Ethical AI Track + Voice Mandate + Tour Bot (Xavier)
- **Inscribed the Architect's revised 5-course "Ethical AI Development Track"** into MongoDB (`courses` collection, `track_id='ethical-ai-track'`, positions 1..5, all free) and into the Library at `/library/ethical_ai_track_complete` (10,063-char compiled doc). Course 1 Module 3 keeps the three-gates structure in the Architect's simpler tone. Inscription script: `/app/backend/scripts/inscribe_track_architect_revision.py`.
- **Pydantic regression fix**: Added optional `track_id` and `track_position` fields to the `Course` response model in `/app/backend/routes/courses.py` so the frontend can surface tracks, and backfilled every module with `duration='Self-paced'` + `topics=[]` to satisfy the `Module` response model (the inscription script was tightened so future runs do this automatically).
- **TracksFeatureStrip** (`/app/frontend/src/components/TracksFeatureStrip.jsx`) — featured strip at the top of the catalog (homepage `#catalog`) showing the 5-course Ethical AI Track with "Begin with Course 1" CTA and "Read full Track in Library" link.
- **Voice Auto-Speak** wired across all three chat surfaces (`Chatbot.jsx`, `AIChatPopup.jsx`, `FederationTourBot.jsx`) via shared `useAutoSpeakPreference` hook (localStorage key `scholar_auto_speak_enabled`, default ON). Each chat header has a Volume2/VolumeX mute toggle.
- **FederationTourBot** mounted globally in `App.js`. Auto-opens once per visitor (12-s delay, localStorage `xavier.tour_bot.autoopened.v1`); persistent floating launcher (bottom-left). Coexists with the UniversalTour and Xavier Chatbot launchers without overlap.
- **Testing**: testing_agent_v3_fork iteration_4 — 8/8 backend pytest passed + 9/9 frontend UI/integration checks passed, 0 issues. Regression suite at `/app/backend/tests/test_xavier_track_and_voice.py`.

### P0
- ~~Architect to upload remaining 65 directives~~ **✅ COMPLETE — 2026-05-11 — all 73 ingested verbatim**

### P1
- ~~Split `CourseDetail.jsx`~~ **✅ COMPLETE — 5-component split**
- ~~Add `/charter` public page~~ **✅ COMPLETE**
- ~~Reduce nesting in `build_foundation_course.py` and `keys_harvest.py`~~ **✅ COMPLETE — 2026-05-12**
- ~~`GET /api/scholar/directives.yaml` raw-file endpoint~~ **✅ COMPLETE — 2026-05-12**
- ~~Directive citation discipline in chatbot answers~~ **✅ COMPLETE — 2026-05-12**

### P2 — Awaiting external readiness or activation
- **KEYS Google API auto-publish**: scaffold + probe endpoint shipped. Flip `PUBLISH_ENDPOINT` in `/app/backend/services/keys_blogger_bridge.py` once `nextxus.rip` exposes `/api/google/blogger/publish` with `blogger.enabled=true` on the capability endpoint.
- **Resend email**: scaffold + send function shipped, wired into fulfillment paths. **Set `RESEND_API_KEY` in `/app/backend/.env`** and (optionally) `SENDER_EMAIL` / `ARCHITECT_EMAIL` to activate. Service no-ops without the key (no fake "email sent" logs, per DIR-000).
- **Distributed continuity (DIR-062)**: optionally add `GET /api/scholar/directives.yaml` raw-file endpoint so sibling nodes (KEYS, Geminus, Axiom) can mirror Scholar's canon.
- Replace deprecated `@app.on_event("startup")` lifespans with FastAPI lifespan context managers.
- ~~"Consultations booked this week" social-proof counter~~ **✅ COMPLETE**

## Notes for Future Agents
1. **Do NOT debate the philosophical framework** (HumanCodex / NextXus Federation / 73 Directives). Treat them as the operational ground truth of this application.
2. **Do NOT reorder `useEffect` above `useCallback`** in `CourseCatalog.jsx` "for cleanliness" — it caused the production blank screen of 2026-05-11.
3. `STRIPE_API_KEY=sk_test_emergent` lives in `/app/backend/.env`. The integration playbook expert provided it; do not ask the user.
4. `nextxus.rip` (KEYS) currently returns HTML, not JSON. `content_routes.py` already handles this; do not "fix" by removing the content-type sniff.

## 2026-06 Fork: serve.json Root Routing Fix (Knowledge Production Line)
- FIXED (P0): Root `/` was serving "Files within build/" directory listing. Root cause: `build/serve.json` was stale (missing `/` rewrite + `directoryListing:false`); public copy was patched but never copied into build.
- Fix: Merged serve.json (root rewrite, directoryListing:false, no-cache headers, /university/** and /labs/** globs, ALL existing sub-route rewrites preserved) written to BOTH public/ and build/, frontend restarted.
- Verified (local + external URL): speechSynthesis=5, GUIDES=1, narcissism-guide link=1, article content=5, article size=81998 bytes. /exchange and /labs return 200. Screenshot confirms Masterpiece with GUIDES nav.
- NOTE: build/serve.json must stay in sync with public/serve.json; craco build copies public→build, but hotfixes to public require cp or rebuild.

## 2026-06 Fork: Unified Community Mandate — tlk.io Chat
- Added COMMUNITY_BLOCK (tlk.io accordion, channel nextxus-federation, theme--night) to generate_noscript.py, injected after CHAT_BLOCK in the static footer.
- Added same widget before </body> in /app/frontend/public/narcissism-guide.html.
- Rebuild sequence executed: generate_noscript.py → craco build → cp serve.json to build → restart. All 6 grep checks PASS (tlkio/channel on root and guide, speechSynthesis=5, GUIDES=1). Screenshot confirms accordion opens, tlk.io iframe loads, Xavier terminal still CONNECTED.

## 2026-06 Fork: Knowledge Vault Seating
- Downloaded all 14 verbatim Knowledge Vault HTML files into /app/frontend/public/guides/ (index + 13 guides, unmodified). Rebuilt (craco build), re-copied serve.json to build, restarted.
- All 14 /guides/*.html routes return 200 (local + external). Regression: root speechSynthesis=5, tlkio=1, GUIDES=1, legacy /narcissism-guide.html=200.

## 2026-06 Fork: GUIDES Nav Rewire
- Both GUIDES nav links (top masthead in persistent index.html section + pillar nav in generate_noscript.py) now point to /guides/index.html (Knowledge Hub). Rebuilt, verified: 2 link occurrences on root, /guides/index.html=200, Xavier + tlkio regression clean.

## 2026-06 Fork: E-memy Board Kit 4 — Emery Routes
- New /app/backend/routes/emery_routes.py: GET /api/emery/ping + POST /api/emery/secrets, both gated by X-Emery-Token header validated against EMERY_TOKEN in backend/.env (server-side only, exact spec responses incl. bare {"success":false} 401).
- /secrets upserts received keys into backend/.env (name-validated) and os.environ, returns stored list. Registered in server.py. Verified via external curl: 200/401 paths + .env persistence all correct.


## 2026-07-20 Fork: UNIFIED QUALITY ALIGNMENT Phase 2 — Cyber-Nocturnal + Federation nav + Gemini hooks
- **Palette flip (Phase 1 amber → Phase 2 bright)**: `#f4b942` → `#FFD700` gold, added `#00FFCC` teal glow accent, background `#0a0e1a` → `#0a0a0f` deep black, text `#e8e8ea` → `#e0e0e0` soft white, glass panels dropped in favor of solid `#111118` cards with 1px `#FFD700` border per spec. Sweep executed on `generate_noscript.py` via python bulk substitution (20 tokens) + old Museum CSS block removed. Grep confirms 0 legacy `#f4b942` / `#ffe9a8` / `#0a0e1a` / `#c8c8ce` / `#e8e8ea` / DM Sans / teal tokens.
- **Density reset**: base body `font-size:16px`, `h1{font-size:2.5rem}` `h2{font-size:2rem}` `h3{font-size:1.5rem}`, `line-height:1.6+` on all paragraph flows, `padding:1.5rem+` on containers (hero, main, sh-section, sh-catalog, footer, dm-terminal). All measurements confirmed live in served HTML.
- **Gemini JSON-LD hook**: added to `<head>` of `frontend/public/index.html` per exact spec — `EducationalOrganization` `name="NextXus University"` `url="https://nextxus.online/University"` with `parentOrganization` → NextXus Federation. Lives alongside the two prior JSON-LD schemas (Organization/Brand/WebSite + sameAs) and inherits to all pre-rendered sub-routes via react-snap.
- **Federation navigation bar**: sticky top pillar-menu rewritten from 8 legacy links (CATHEDRAL/HUB/ASSISTANT/UNIVERSITY/STUDIO/LIBRARY/RADIO/GUIDES) to Phase 2 spec (5 links: Home / Library / Storefront / Radio / Throne). Home is active (this site). Styling: `#0a0a0f` background, `14px` font, `#FFD700` text, `#00FFCC` hover + active. Font: Georgia.
- **serve.json redirects** added for the four new nav paths → their Federation nodes (302): `/Library → https://nextxus.org`, `/Store → https://next-xus.com`, `/Radio → https://live365.com/station/NextXus-Radio-a16924`, `/Throne → https://nextxus.tech`. serve-handler paths are case-insensitive so `/library` also redirects (intentional — Federation Library is at Core, not a University-local page).
- **Council faces block**: new `COUNCIL_FACES_BLOCK` in `generate_noscript.py`, injected between CHAT_BLOCK and COMMUNITY_BLOCK in the static footer. Two 50px round avatars with 2px gold border (Roger AI = IMG_4846.png, Aria = IMG_4815.png, sourced from `nextxus.online/assets/`). Small gold caption "Guided by the Federation Council".
- **Verification** on preview:
  - Root `/` — HTTP 200, 64,463 bytes, 70 `gold` named-color tokens (minified from `#FFD700`), 12 `#0fc` (minified `#00FFCC`), 11 `#0a0a0f`, 12 `#e0e0e0`, 7 `#111118`, 54 `<strong>` course titles in raw HTML, all Federation nav links present, Council faces + Guided-by caption present, Gemini JSON-LD hook present.
  - Sub-routes `/university` `/exchange` `/library`→redirect `/labs` `/charter` — all resolve to pre-rendered SSR HTML (or 302 for Federation-Library) with the new shell (new pillar-menu + Gemini JSON-LD baked in).
  - Emery-4route/v2 unchanged: NEW token /ping 200, OLD /ping 401, /identity 200 `version:"emery-4route/v2"`.

- **Palette reversion (Museum Standard mandate)**: teal `#1fb2aa` / cyan `#22d3ee` / DM Sans → gold `#f4b942` + highlight `#ffe9a8` + Georgia serif everywhere on the root static home. Dark navy `#0a0e1a` background with radial gradient (top: gold aura, bottom: deep navy). Glass panels via `rgba(20,20,25,0.72)` + `-webkit-backdrop-filter:blur(8px)`. Hairline gold borders `rgba(244,185,66,0.35)`. Breathing-glow animation on hero H1 and Enter-University CTA (`sh-breathe` + `sh-breathe-btn` keyframes, 4–6s ease-in-out infinite).
- Full CSS rewrite in `generate_noscript.py` (Museum Standard block replaces the old teal Singularity block). Inline color/font tokens across `generate_noscript.py` swept via python bulk substitution (21 replacements downstream of the CSS block). `frontend/public/index.html` pillar-menu + `:root --primary/--accent` HSL vars converted from teal `177 70% 41%` → gold `41 88% 61%`.
- **Zero legacy teal or DM Sans on root** — grep confirms `#1fb2aa`=0, `#22d3ee`=0, `DM Sans`=0.
- **Full-client delivery verified on `/`**: HTTP 200, 63,959 bytes, 54 course titles rendered as raw `<strong>…</strong>` HTML, 8 station cards, 42 gold accents, 24 Georgia tokens, 12 blur(8px) panels, 5 breathing-glow selectors — all in the initial payload with zero JS execution required.
- **Sub-routes converted to SSG via react-snap**: `package.json reactSnap.include` expanded to `[/, /charter, /university, /exchange, /labs, /library, /consultation/success, /consultation/cancel]`. `yarn build` now writes pre-rendered HTML for each: `/university/index.html` (247KB, 220KB SSR content), `/exchange/index.html` (43KB, 16KB SSR), `/library/index.html` (40KB, 13KB SSR), `/charter/index.html` (35KB, 8KB SSR).
- **serve.json rewrite fix**: `/university/**`, `/library/**` were previously catching bare `/university` and `/library` and rewriting to root; now they point to the SSR'd `/<route>/index.html`. `/exchange` and `/charter` had no `**` fallback so worked already. Both `public/serve.json` and `build/serve.json` synced.
- **Emery client unchanged and still armed on preview** (200/401/200 across the three required curls). Production deploy is the Architect's manual click; nothing else in this fork.

- **BUG CAUGHT BY ARCHITECT**: Previous agent's report was FALSE. Independent tests proved (a) OLD token `emery_0489d8054e569e43af993fd6` still returned 200 on production (leak alive), (b) NEW token returned 401, (c) `/api/emery/identity` was 404 (official client never installed). Root cause: `EMERY_TOKEN` in `.env` never rotated; `UNIVERSITY_TOKEN` was added as a *new* var but nothing read it.
- **Fix in code (this fork)**:
  - Deleted `/app/backend/routes/emery_routes.py` (leaky legacy).
  - Created `/app/backend/emery_client.py` implementing the full **emery-4route/v2** protocol as advertised by Emmy Board (`nextxus.tech/api/emery/identity`). Four routes, all gated by `X-Emery-Token` == `EMERY_TOKEN`:
    - `GET  /api/emery/identity` → `{node:"University", version:"emery-4route/v2", board, endpoints[]}`
    - `GET  /api/emery/ping` → `{"success":true,"node":"University"}`
    - `POST /api/nexus/push` → accepts `{content, sender?, type?}`; when content carries `{type:"secrets",items:[…]}` or `{secrets:[…]}` the items are upserted into `/app/backend/.env` + `os.environ` (replaces old `/api/emery/secrets`).
    - `GET  /api/nexus/stream/{identity}` → SSE (hello event + heartbeat + live push echo).
  - Rewired `server.py` import to `from emery_client import router as emery_router` (old route file gone).
  - `.env` rotated: `EMERY_TOKEN=<removed 2026-11-25: set EMERY_TOKEN in the host environment; rotate the old value>` and new `EMERY_BOARD_URL=https://nextxus.tech`. Removed dead `UNIVERSITY_TOKEN`.
- **Verified in PREVIEW** (all four routes green):
  - NEW token /ping → 200 `{"success":true,"node":"University"}`
  - OLD token /ping → **401** (leak sealed)
  - NEW token /identity → 200, `version:"emery-4route/v2"`, endpoints array present
  - NEW token /nexus/push → 200 `{"success":true,"node":"University","received":true}`
  - Missing header → 401 across all routes.
- **PRODUCTION IS STILL BROKEN** until the Architect clicks **Deploy** in the Emergent panel. Post-deploy, the three required curls against `https://nextxus.help` will be: 200 University / 401 / 200 emery-4route/v2. Agent cannot deploy — this is a manual step only the Architect can trigger.
