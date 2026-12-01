# Metrix AI Engine Enhancement Guide for Builders

**Version target: 2.9.4+**  
**Audience: junior / mid builder who needs concrete tasks, not philosophy.**  
**Goal: touch as many core engine elements as possible, strengthen them, improve existing, add new where gaps exist.**  
**Constraint: do not break the deterministic core. No yield promises. No exchange orders from core. Keep footprint small. No heavy model weights by default.**

## Core Philosophy (keep this)
- Terminal is IN → OUT → REALIZE. Not a chat. Not an eighth product.
- Cash tables: what came in, what is due, what can be paid. Bridge between them.
- Partners and friends work through the system (tables + contours), not personal trust.
- Shell (operational envelope) is paid separately from the product/good.
- Flaky participants (who do not inform actions, retreat, do not show themselves) stay outside. No chasing. Explicit signals only.
- Scientific and equipment modules (chemistry, energy, converters, math models) are real and named. Ideal form is the difference from current.

## Priority 1 — Pure Vehicle (backend/core/pure_vehicle/)
1. **scientific_agents.py** (new) — already added. Extend with more local cards for concrete products (supplements, wine, fish, confectionery, restaurants). Add more converter specs and energy balances. Keep it tiny.
2. **harness.py** — already expanded with scientific readers. Add more readers if needed (regeneration, physical_security). Ensure `read_note` and `harness` stay under 10 ms.
3. **terminal.py** — hook `scientific_terminal_hook` into `constructor` when domain detected. Strengthen `_realize` with cash bridge check.
4. **catalog.py**, **community.py**, **traction.py**, **vision.py**, **npodp.py**, **sandbox.py**, **shell.py**, **lanes.py** — review and add 2–5 lines each that reference cash mutuality or reliability where relevant. Do not rewrite.
5. Export everything cleanly from `__init__.py`.

## Priority 2 — Contours (backend/contours/)
1. **cash_mutuality.py** (new) — already added. Wire it into `process_os.py` Monday report. Add endpoint in `api/routes/contours.py` if missing: POST /cash/table, /cash/bridge, /cash/view.
2. **process_os.py** — add optional cash table requirement before Stage 1 for certain SKUs. Strengthen SLA with reliability ghost_score.
3. **eval_protocol.py**, **flight_recorder.py**, **onprem.py**, **compute_broker.py**, **cold_chain.py** — add one reliability or cash check each. Keep existing logic.
4. **partners.py**, **store.py**, **spiritual.py**, **heavy_launch.py** — integrate dominant_sides from reliability.

## Priority 3 — Core Business Gen & Circle System
1. **business_gen/** — especially `generator.py`, `robotics_harness.py`, `rd_reader.py`, `assist_agent.py`, `services_catalog.py`. Add scientific domain routing and cash bridge awareness. Strengthen acceptance forecast with reliability signals.
2. **circle_system/** — `deep_tech_pipeline.py`, `resource_chain.py`, `knowledge_libs.py`, `niche_answer_base.py`. Inject ideal-form delta from scientific agents. Add flaky filter so non-signalers do not enter deep rooms.
3. **content_closer/**, **coop/** — minor: require explicit signal before deeper access.

## Priority 4 — Reliability & Access
1. **reliability.py** (new) — already added. Call `subscriber_contour` from access.py and community functions. Log ghost_score in flight recorder.
2. **access.py**, **a2a_screener.py**, **agent_studio.py** — gate deeper contours on `shell_access` from reliability.
3. Dominant sides of subscribers: surface them in Monday report and partner view.

## Priority 5 — API Routes & Main
1. **api/routes/** — add thin routes for scientific_harness, cash_mutuality, reliability if not present. Keep them under existing routers (contours, pure_vehicle, analytics).
2. **main.py** — ensure new modules are importable. No new heavy middleware.
3. **config.py** — add optional flags: ENABLE_SCIENTIFIC_AGENTS, ENABLE_CASH_MUTUALITY, ENABLE_RELIABILITY (default True, cheap).

## Priority 6 — Tests & Docs
1. Add 5–10 pytest cases in tests/ for the new modules (scientific pipeline, cash bridge, flaky detection).
2. Update README.md version and list the new engine capabilities.
3. Site (public/) — only description tweaks if needed. Target audience: people who want concrete product now, not waiting. Explicitly note that non-signalers stay outside.

## What NOT to do
- Do not load large model weights.
- Do not promise yield or place exchange orders from core.
- Do not chase flaky users.
- Do not turn the terminal into a chat.
- Do not create an eighth product.
- Keep all new code local-first and under a few hundred lines per file where possible.

## Acceptance
- `pytest tests -q` still passes.
- Health endpoint still green.
- New scientific, cash, and reliability functions importable from their modules.
- Version bumped.
- Push to main deploys (Railway API + Vercel public).

Work through the list top to bottom. Touch every listed file at least once with a small strengthening change. Add new files only where the gap is clear.
