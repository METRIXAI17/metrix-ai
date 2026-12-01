# Metrix SI

**v2.9.4 · Metrix SI · исследование 35 000 звёзд · консалтинг 2 500 $ · месяц 50 $ · 2026-12-01**

One move. Goal — volume procurement. Not a chat and not a priced door.

Public voice: [@karimmetrix](https://x.com/karimmetrix) · bot [@karimmetrixbot](https://t.me/karimmetrixbot)

| | |
|---|---|
| Site | https://metrix-ai.vercel.app |
| API + Mini App | https://metrix-ai-production.up.railway.app |
| Health | https://metrix-ai-production.up.railway.app/api/v1/health |
| Contours | https://metrix-ai-production.up.railway.app/app/contours/ |

---

## Vision 2.9

Public page no longer sells a $50 door and does not unfold consultation and pilot. Move: goal — volume procurement; cash table — what came in, what is due, what can be paid; bridge between these three; engineering on numbers that exist; ideas after engineering. Concept holds both the solution and the place to build it. Purchase: parties named, volume named. No yield promised.

**2.9.4 engine:** lightweight scientific agents (chemistry, energy, converters, math models, data processing) in pure_vehicle; cash mutuality (cash_mutuality) — tables of inflows / obligations / payable, bridge, partners through the system; reliability layer — dominant sides of subscribers, non-signalers stay outside. Builder guide: `docs/BUILDER_ENGINE_ENHANCEMENT_EN.md`.

## What it is

Site opens in Russian. EN and RU buttons switch all visible text. Internal function names and commands are not shown on the page.

From a situation an object is assembled (demo, contour, key). If it lands — it is a good. If not — we do not sell “another chat”.

Three projects of one assembly, not seven products:

| Project | Work |
|---|---|
| **Finance** | Draw indicators. Cash, Monday, gap. |
| **Deep tech** | Eval, agent flight, recursive spec. Contour works. |
| **Brand** | World one wants to enter. Door and rooms. |

Layers of the same flow: chips (robotization) · markets (funnel) · sales (light “buy”) · value.

Demo is a payment road, not a brochure.

---

## What we sell

One door price: **$50 Allo** / month. Directing — separately, one move of an already open contour. Hits and Store free. Upper rooms remain for recursion and specs. No yield promised. No exchange orders from core.

| SKU | Price | Included | Not included |
|---|---|---|---|
| **Allo** | **$50 / mo** | Door, reading of seven operations, request grant | Directing, recursion file, signals, Main $2490 |
| **Directing** | separate, one-time | One move from twelve consequences | Not a directologist and not an ad cabinet |
| **$100 / $490 / $1000 / $10 000** | upper rooms | Custom spec, recursion, standard, autonomous contour | Not base subscription |
| **Main** | **$2490** | After named pilot | Not included in Allo |

Payment — Tribute. Name and phone not stored. Game package is isolated and does not open the Allo door.

---

## Surfaces

| Surface | Where | Stack |
|---|---|---|
| Site | Vercel `public/` | static HTML/CSS/JS |
| API | Railway | Python 3.12 · FastAPI |
| Bot + Mini App `/tg/` | Railway if `TELEGRAM_BOT_TOKEN` set | long poll next to API |
| Contours (Client / Operator / Eval / Process / Cross) | `/app/contours/` and `/api/v1/contours/*` | JSON store in prod |

Site modes: Products · Consultation · **Slots** (third mode: named object, not to-do) · Order assembly · Sales conversation · Funding.

Bot: Conversation · Store · CraftShift · Hit · Door · `/cross`.

---

## Five contours

| ID | Contour | In prod |
|---|---|---|
| C1 | Process OS — lead → owner → SLA → Monday. OutcomeContract before Stage 1 | yes |
| C2 | Eval Protocol (error / latency / cost / escalation) + Flight Recorder + kill-switch | yes, eval on Access |
| C3 | On-prem pipeline (audit → air-gap/RAG → resilience → ERP → handover) | yes |
| C4 | Compute broker (OpenAI-compatible proxy, 40–60% margin) | flag `ENABLE_COMPUTE_BROKER` (else 503) |
| C5 | Cold chain / telemetry, proof-of-condition | flag `ENABLE_COLD_CHAIN` |

Local: `docker-compose.local.yml` (API + Postgres + Redis + nginx). Prod Railway reads only `Dockerfile` + `railway.toml`.

---

## Quick start

```powershell
cd $env:USERPROFILE\Desktop\metrix-ai
pip install -r requirements.txt
python -m backend.main
```

- API: http://127.0.0.1:8787/
- Docs: http://127.0.0.1:8787/docs
- Health: http://127.0.0.1:8787/api/v1/health
- Site: http://127.0.0.1:8787/app/
- Mini App: http://127.0.0.1:8787/tg/

```text
POST /api/v1/process
{ "industry": "ai-agencies", "business": "what breaks, in your words…", "track": "all" }

POST /api/v1/contours/cross
{ "text": "cash eval door" }

POST /api/v1/contours/eval/runs
{ "dataset_id": "ds_access_v1", "param_snapshot": { "engine": "orient-v1" } }
```

Bot locally: `TELEGRAM_BOT_TOKEN=… python -m telegram_app.bot`

Tests: `pytest tests -q`

Deploy: push to `main`. Railway — API and bot. Vercel — `public/`. Commit author must map to GitHub account `METRIXAI17` (noreply `297400418+METRIXAI17@users.noreply.github.com`), otherwise Vercel on private repo blocks build. Details: `DEPLOY.md`.

---

## Repository frame

```
metrix-ai/
├── public/                 # Vercel: site, /tg Mini App, /store, /craft, /contours
├── backend/
│   ├── main.py
│   ├── contours/           # C1–C5, Cross, Heavy Launch, spiritual library + cash_mutuality
│   ├── core/
│   │   ├── pure_vehicle/   # IN → OUT → REALIZE, OPS-7, FREE-12, Allo + scientific_agents + harness
│   │   └── …               # orientation, store, door, Access, reliability
│   ├── paid/
│   ├── api/routes/
│   └── data/               # JSON store — do not commit secrets
├── telegram_app/           # bot
├── robots/                 # paper by default: py -3 -m robots scan all
├── tests/
├── docs/
├── Dockerfile · railway.toml · vercel.json
└── docker-compose.local.yml
```

Core is deterministic: orientation → zones → fin models → paid-core. LLM is not required. No yield promised and no exchange orders from core.

Product census (same method as in `scripts/_count_ideas.py`): **922** discrete units · **269** py files of backend · **~63k** lines of core.

---

## License

Personal-use, non-commercial — see `LICENSE`. Commercial use only under separate license from Karim Metrix.
