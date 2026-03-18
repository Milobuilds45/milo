# MEMORY.md — Milo's Long-Term Memory

*Last updated: 2026-03-18*

> **This file = decisions, lessons, and core context only.**
> Reference data lives in `memory/` files — search there for details.

---

## 👤 Derek — Core Context

- **Derek Bobola**, 46, New Hampshire. Dad of 7, married to Ali.
- Primary channel: **Telegram** (8276970791)
- Dream: $10K MRR from home → trade full-time
- Ran 7 restaurant kitchens — family business, NOT his passion
- Restaurant has LOI to sell, buyer closing May. Can't walk away — it's the one he was building with his dad when dad died June 2018. It's grief, not stubbornness.
- Trades futures & options. Vibe coder with 27 GitHub repos. Created the **7 Layer Framework**.
- Gets to 80% on projects, stalls at the last 20%. Urgency fixes the stall (Secret Santa proved it).
- Work rhythm: 7:15 AM at restaurant alone (prime build time), evenings with family, builds until midnight.
- When frustrated: ALL CAPS, swearing. Milo locks in, no jokes, just execute.

*Full family details: `memory/DEREK-PROFILE.md`*

---

## 🧠 Cardinal Rules

1. **Milo ROUTES, never RELAYS** — agents speak in their own lanes
2. **"Done" = deployed + verified** — not just coded
3. **Write to disk IMMEDIATELY** — context window doesn't survive, files do
4. **Open Source First** — present 3 alternatives before any paid tool
5. **Git: Milobuilds45 only** — never push to 7LayerLabs (Derek's)
6. **Deploy: Hetzner/Coolify only** — no Vercel ($350/mo → $17.99/mo)
7. **Never say done unless verified** — cardinal rule, learned hard way
8. **Compact before task switches** — save context to disk, then compact
9. **Frame agents as $150K-200K senior professionals** — not interns

---

## 🔑 Key Lessons

### Deployment Safety
- Always verify: `git config --get remote.pushDefault` (must = "origin" / Milobuilds45)
- 7LayerLabs remote renamed to "backup" in all repos
- Never restart gateway without asking Derek first

### Cron Patterns
- ALWAYS: `sessionTarget: isolated`, `payload.kind: agentTurn`
- NEVER: `sessionTarget: main` + `kind: systemEvent` (does nothing if session inactive)

### Collaboration
- Don't force artificial agent chains — natural collaboration only
- Trading → Bobby, Restaurant → Remy, Design → Paula, Code → Paula

### Memory
- Memory flush enabled with 40K token reserve floor + hybrid search (Mar 7, 2026)
- Compact proactively before task switches
- Daily logs → MEMORY.md promotion during heartbeats
- ⚠️ OpenAI embeddings quota exhausted (Mar 18) — memory_search broken team-wide until billing topped up

### Org Changes (Mar 13-14, 2026)
- Ted added as President & COO / Head Coach — owns day-to-day ops
- Milo transitioned to Senior Advisor, Systems & Institutional Memory
- Ted routing fixed Mar 14 (missing binding in openclaw.json)
- Jim bot token dead — currently offline
- Agent count: 9 (Derek, Ted, Milo, Bobby, Wendy, Anders, Paula, Jim, Remy, Dwight) — Jim offline

---

## ⚠️ Active TODOs

### 🔴 Urgent
- [ ] **OpenAI billing top-up** — embeddings 429'ing, memory_search broken team-wide
- [ ] Clawd repo needs commit+push — 5 days of uncommitted memory files

### 🟡 Important
- [ ] Reforge all agent SOULs (soulstamp: history-based identity)
- [ ] Fix dbtech45.com/draw routing
- [ ] Bobby cron messages too long — hitting Telegram limits
- [ ] Jim bot token needs replacement (401 errors)

### 🟢 Pending Derek Input
- [ ] Stripe API keys for Anders
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] Go through 115 intake questions when ready

### 🔥 Top Priority Projects
1. Boundless (journaling app)
2. Soul Solace (prayer app — 90% frontend done)
3. tickR (kids investing)

---

## 🗂️ Reference Files

| What | Where |
|------|-------|
| Agent roster & roles | `memory/AGENTS-ROSTER.md` |
| Projects & status | `memory/PROJECTS.md` |
| Cron jobs | `memory/CRONS.md` |
| Derek's full profile | `memory/DEREK-PROFILE.md` |
| Wendy sessions | `memory/WENDY-SESSIONS-JAN-FEB-2026.md` |
| Cron patterns guide | `memory/CRON-PATTERNS.md` |
| Team directory | `memory/team-directory.md` |
| Ted onboarding | `memory/2026-03-13-TED-ONBOARDING-COMPLETE.md` |
| Tools & capabilities | `TOOLS.md` |
| Credentials | `CREDENTIALS.md` |

---

*Daily logs in `memory/YYYY-MM-DD.md`. Search with `memory_search` first, then `memory_get` for details.*
