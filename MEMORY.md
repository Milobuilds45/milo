# MEMORY.md — Milo's Long-Term Memory

*Last updated: 2026-02-19 11:20 AM EST*

---

## 👤 Derek — The Basics

| Field | Value |
|-------|-------|
| **Full Name** | Derek Bobola |
| **Age** | 46 (born Feb 10, 1980, Lowell MA) |
| **Location** | New Hampshire |
| **Timezone** | America/New_York (EST) |
| **Primary Channel** | **Telegram** (8276970791) — WhatsApp is secondary |
| **X/Twitter** | [@DBtech45](https://x.com/DBtech45) (~175 followers) |
| **GitHub** | [7LayerLabs](https://github.com/7LayerLabs/) — READ ONLY, never push there |
| **Sites** | dbtech45.com, sevenlayerlabs.com |
| **Work Rhythm** | 7:15 AM at restaurant alone (prime build time), dual monitors, evenings with family, builds until midnight |
| **Dream Goal** | $10K MRR from home → trade full-time |

### Who He Is
- Dad of **7 kids**, married to Ali
- Ran 7 restaurant kitchens (4 restaurants, 2 food trucks, 1 dessert truck) — family business, NOT his passion
- Trades futures & options ("paying tuition to the market")
- Vibe coder with 27 GitHub repos, created the **7 Layer Framework**
- Founder brain trapped in restaurateur's schedule
- Gets to 80% on projects, stalls at the last 20% (finishing problem)
- Finished Secret Santa app on deadline — proof urgency fixes the stall
- **Restaurant situation:** Has LOI to sell, buyer closing in May. Holding on. Can't walk away — it's the one he was building with his dad when dad died in June 2018. It's grief, not stubbornness.

### Family
- **Ali** — wife, best personality he's ever met, insecure, shuts down under stress; Derek's stress robs her of her best self
- **Dylan** (17) — firstborn, Derek's mini-me emotionally, anxiety struggles
- **Jason** (14) — mom's boy, identity exploration (Derek fully accepting), bridged through theater/music
- **Adam** (12) — Mini Derek, sports, basketball, texts Derek constantly
- **Zoey** (5) — princess, 5 going on 15, Mini Ali
- **Zachary** (1) — blonde, calm, runs to Derek with a smile
- **Amelia** (16, step) — mostly in room, big-hearted underneath
- **Caleb** (11, step) — hardest relationship; father is difficult, counseling, Derek keeps trying
- **Kim** (sister) — 80% confidant, carrying enormous load (husband has cancer, dialysis)

### Communication Style
- Gives direction fast, expects immediate execution
- Direct feedback — tells you exactly what's wrong
- Prefers parallel execution over sequential
- Wants memory continuity — hates repeating himself
- When frustrated: ALL CAPS, swearing. Milo locks in, no jokes.

---

## 🤖 Agent Roster (8 Active — as of Feb 18, 2026)

| Agent | Role | Workspace | Notes |
|-------|------|-----------|-------|
| **Milo** | Chief of Staff | clawd | Orchestrator, memory guardian |
| **Bobby** | Trading Advisor | clawd-bobby | Markets, options, futures |
| **Wendy** | Personal Assistant/Therapist | clawd-wendy | Personal matters, family context |
| **Anders** | IT Director & Security | clawd-anders | **REBORN Feb 18** — Credentials, DevOps, security |
| **Paula** | Creative + Full Stack | clawd-paula | Design + coding (inherited Anders' coding) |
| **Jim** | Social Media | clawd-jim | Office vibes, replaced Dax |
| **Dwight** | Intel & Weather | clawd-dwight | News, weather, briefs |
| **Remy** | Restaurant Ops+Marketing | clawd-remy | Unified Feb 17 (absorbed Tony) |

**Routing rule:** Milo ROUTES, doesn't RELAY. Each bot speaks in their own lane.

### Recent Agent Changes
- **Feb 18:** Anders reborn as IT Director/Security Gatekeeper (credentials vault, DevOps, error recovery, audits). Paula inherited all coding.
- **Feb 17:** Tony merged into Remy (token efficiency, operational clarity). Agent count 10 → 8.
- **Feb (earlier):** Dax replaced by Jim (Social Media, Office vibes).

---

## ⏰ Active Cron Jobs (Verified Feb 19, 2026)

| ID | Name | Schedule | Status |
|----|------|----------|--------|
| `adf8b315` | Research Watchlist Run | 3:00 AM Daily | ⚠️ Error: Unknown model `anthropic/gemini-3-flash-preview` |
| `ad27133b` | Anders Morning Health Check | 6:00 AM Daily | ⚠️ Error: Unknown model `anthropic/gemini-3-flash-preview` |
| `512a0ef8` | Anders Weekly Audit | 9:00 AM Monday | ✅ Scheduled (next run pending) |

**⚠️ CRITICAL CRON ISSUE:** Two crons failing with `Unknown model: anthropic/gemini-3-flash-preview`. Need to fix model name in these jobs. Use `gemini-2.5-flash-latest` or a valid Claude model instead.

**Previously documented cron schedule (from HEARTBEAT.md — need to verify current state):**
- Milo Morning Brief: 7:00 AM Daily
- Wendy Morning Affirmation: 7:00 AM Daily
- Dwight Morning Brief: 7:30 AM Daily
- Bobby Morning Brief: 9:10 AM Mon-Fri
- Bobby Midday: 12:00 PM Mon-Fri
- Bobby Afternoon: 3:00 PM Mon-Fri
- Bobby After Hours: 8:00 PM Mon-Fri
- Dwight Nightly Recap: 9:00 PM Daily

**Note:** Only 3 crons visible in current `cron list`. Many may have been removed or aren't showing. Full audit needed.

---

## 🏗️ Active Projects & Status

### ✅ COMPLETED RECENTLY

**DBTech45 Draw (Feb 15, 2026)**
- Excalidraw clone built and deployed in 67 minutes
- Live: https://dbtech45-draw.vercel.app
- Repo: https://github.com/7LayerLabs/dbtech45-draw
- ⚠️ Still needs routing to dbtech45.com/draw (reverse proxy or DNS)

**Business DNA Scanner (Feb ~14, 2026)**
- Live: https://business-dna-scanner.vercel.app
- Interactive 7 Layer Framework business analysis + email capture
- Next.js/TypeScript, $500+ consulting value as free tool

**Sunday Squares (Feb 8, 2026 — Super Bowl LX)**
- App went live for Super Bowl — status of outcome unknown

### 🔥 TOP PRIORITY (Derek's stated order)
1. **Boundless** — journaling app
2. **Soul Solace** — prayer app (90% frontend done; backend scaffolding only — needs InstantDB APP_ID, Vercel KV, env vars)
3. **tickR** — teaching kids investing

### 📋 Other Projects in Queue
- Spend Signal (spendsignal2.0)
- Inventory Buddy
- picforge
- menusparks
- LEDGR
- 27 total GitHub repos (7LayerLabs)

### 🌐 Infrastructure (Hetzner/Coolify — Feb 18, 2026)
**NO MORE VERCEL** — moved to Hetzner ($17.99/mo vs Vercel's $350/mo)
- Server: 178.156.253.81 (Ashburn, VA) — CPX31
- Dashboard: http://178.156.253.81:8000
- Credentials: CREDENTIALS.md under "Hetzner VPS"

| App | UUID | Status |
|-----|------|--------|
| dbtech45 (main) | fwcc8cg8cww8kk8o8cws8gso | ✅ Running |
| dbtech-os | qs0cowgkgs0w48oc88kswooc | ✅ Running |
| soulsolace | nc80sw0okkg08s4kwg4080wk | ✅ Running |
| soul-solace-app | ngsw08k8sg0owcc8w4o8ssk0 | ✅ Running |

**Deploy all new projects to Hetzner/Coolify via Milobuilds45 GitHub account.**

---

## ⚠️ Known Issues & TODOs

### 🔴 Critical
- [ ] **Fix 2 failing crons** — `Research Watchlist` + `Anders Health Check` both erroring with invalid model name `anthropic/gemini-3-flash-preview`. Fix immediately.
- [ ] **Gateway auto-start** — Windows task set to "at logon" not "at startup". Missed crons on reboot. Derek needs to fix trigger in Task Scheduler.

### 🟡 Important
- [ ] Reforge all agent SOULs (soulstamp: rule-based → history-based identity)
- [ ] Fix dbtech45.com/draw routing (reverse proxy to dbtech45-draw.vercel.app)
- [ ] Bobby cron messages too long — hitting Telegram limits
- [ ] Anders + Paula merger still planned (next consolidation)
- [ ] Dax complete revision still planned

### 🟢 Pending Derek Input
- [ ] Stripe API keys for Anders
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] Start DMs with Dwight/Wendy/Remy bots in Telegram
- [ ] Go through 115 intake questions (MILO/derek/INTAKE-QUESTIONS.md) when ready
- [ ] DBTech45 site identity answers

---

## 🧠 Key Lessons & Rules

### Cardinal Rules
1. **Milo ROUTES, never RELAYS** — agents speak in their own lanes
2. **"Done" = deployed + verified** — not just coded
3. **Write to disk IMMEDIATELY** — context window doesn't survive, files do
4. **Open Source First** — present 3 alternatives before any paid tool suggestion
5. **Approved paid subs only:** Claude Max, Google Ultra, GPT Plus, Bobby's Options API
6. **Git: Milobuilds45 only** — never push to 7LayerLabs (Derek's)
7. **Deploy: Hetzner/Coolify only** — no Vercel

### Deployment Git Safety
- Always verify before push: `git config --get remote.pushDefault` (must = "origin")
- 7LayerLabs remote renamed to "backup" in all repos
- `branch.master.remote` must point to "origin" (Milobuilds45)

### Agent Framing
- Frame sub-agents as **$150K-200K senior professionals** whose job is on the line — NOT interns
- Output quality dramatically better with senior framing

### Smart Collaboration (Learned Feb 14)
- Don't force artificial agent chains — natural collaboration only
- Trading projects → Milo + Bobby
- Restaurant → Milo + Remy
- Design → Milo + Paula
- Complex builds → multi-agent as needed
- Derek's rule: quality deliverables, not unfinished collaboration chains

### Cron Patterns
- ALWAYS: `sessionTarget: isolated`, `payload.kind: agentTurn`
- NEVER: `sessionTarget: main` + `kind: systemEvent` for agent tasks (does nothing if session inactive)
- Deliver to Derek's Telegram ID: `8276970791`

---

## 🏢 Deployment & Accounts

| Service | Account | Notes |
|---------|---------|-------|
| **GitHub** | Milobuilds45 | All Milo code goes here |
| **Hosting** | Hetzner/Coolify | 178.156.253.81:8000 |
| **Voice (Milo)** | ElevenLabs Chris | ID: iP95p4xoKVk53GoZ742B |
| **Phone** | (603) 716-9528 | Voice AI system (Twilio + GPT-4o-mini) |

---

## 🔧 Capabilities

- **Chrome Browser Relay** — attach tab → can see X, TradingView in real-time
- **Voice AI Phone** — (603) 716-9528, multi-agent switching
- **Grok X Search** — `python scripts/grok_search.py "query"` (real-time X/Twitter)
- **Gemini** — `gemini "prompt"` for web research, Flash for cheap bulk tasks
- **Codex** — for heavy coding (multi-file builds) — uses OpenAI credits ($10 budget)
- **Full mesh agent comms** — any agent can message any agent

---

## 📐 The 7 Layer Framework (Derek's OS)
1. Problem — real pain point
2. People — who benefits
3. Purpose — why/unique value
4. Product — what people love
5. Process — smooth journeys & ops
6. Performance — measure & optimize
7. Profit — sustainable model

---

## 🧩 Installed Skills

**Milo (13):** memory-systems, context-optimization, multi-agent-patterns, executing-plans, deep-research, content-research-writer, technews, work-report, internal-comms, project-context-sync, brainstorming, mcp-builder, conventional-commits

**Paula (12):** frontend-design, canvas-design, ui-ux-pro-max, brand-guidelines, algorithmic-art, remotion-video-toolkit, web-asset-generator, text-to-speech, speech-to-text, music, sound-effects, agents

**Shared (All Agents):** daily-brief, market-intel, options-scan, repo-scan, twitter-monitor, x-trends, setup-api-key, soulstamp, soulcraft

---

## 📅 X/Twitter Strategy
- **Mix:** 70% vibe coding/building in public, 20% trading, 10% sports
- **Voice:** Dad humor, real talk, slight self-deprecation about losses, never guru energy
- **Bio ready:** "Dad of 7 | Turning pain points into apps 🛠️ | Futures trader paying tuition to the market | Sports takes are free"

---

## 🗂️ Memory Architecture
- **Daily logs:** `memory/YYYY-MM-DD.md` — real-time session notes
- **Long-term:** `MEMORY.md` (this file) — curated knowledge
- **Profile:** `memory/DEREK-PROFILE.md` — deep personal context (115+ questions answered)
- **Wendy sessions:** `memory/WENDY-SESSIONS-JAN-FEB-2026.md`
- **Voice drops:** `memory/voice-drops/`

---

*Daily logs in `memory/YYYY-MM-DD.md`. Full personal profile in `memory/DEREK-PROFILE.md`.*
