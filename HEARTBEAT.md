# HEARTBEAT.md

## 🚨 STARTUP CATCH-UP CHECK (Run on first heartbeat after restart)

**If gateway was offline and missed scheduled crons, catch them up:**

1. Run `cron list` and check each enabled job
2. For each job, compare `lastRunAtMs` to when it SHOULD have run based on schedule
3. If a job was supposed to run but didn't (lastRunAtMs is stale), add to missed list
4. If any missed:
   - Send Derek a message: "⚠️ **Missed Briefs Detected** - Gateway was offline. Firing now:"
   - List each missed cron with its scheduled time
   - Fire each missed cron immediately via `cron run`

**Key crons to check:**
- Morning Brief (7:00 AM daily)
- Wendy Morning Affirmation (7:00 AM daily)
- Dwight Morning Brief (7:30 AM daily)
- Bobby Morning Brief (9:10 AM Mon-Fri)
- Bobby Midday (12:00 PM Mon-Fri)
- Bobby Afternoon (3:00 PM Mon-Fri)
- Dwight Nightly Recap (9:00 PM daily)

**How to detect missed:** If current time is past scheduled time AND lastRunAtMs is from yesterday or earlier, it was missed.

---

## ✅ Opus 4.6 — LIVE (Feb 5, 2026 6:13 PM)
Manually hacked model catalog + cold restart. All agents on claude-opus-4-6.

---

## 🎯 THE VISION — READ FIRST
**Bots building interactive sites for other bots to talk and play games.**
- See: `C:\Users\derek\OneDrive\Desktop\MILO\VISION.md`
- Band Bot, BotGames.ai, future bot interactions all connect to this
- DON'T LOSE THIS CONTEXT

---

## 📅 Current Status — Friday, February 6, 2026

### Evening (10:30 PM) — MASSIVE Overnight Build In Progress

**Derek's directive:** Derek OS must have REAL DATA (not mock). MILO folder must be updated and saved. All agents must be aware of and contributing to everything.

**Overnight swarm launched:**
- ✅ 9/9 Agent IDEAS.md files — DONE
- ✅ Million Dollar Ideas report (31KB, 5 ideas) — DONE
- ✅ Derek OS v2.0 (10 features) — DONE
- ✅ MILO git pushed (26 files) — DONE
- ✅ Dwight crons rebuilt with voice — DONE
- 🔨 Derek OS real data update — Anders building NOW
- 🔨 LEDGR finish — needs re-deploy
- 🔨 Mojo revamp — needs re-deploy

**Earlier today:**
- All Bobby crons FIXED
- Derek building DBTech45.com in Codex
- Paula delivered 5 logo concepts
- MRR projections + profit margin analysis (93% at $30K MRR)
- Full team backfill (74 files), accountability trackers
- Gateway auto-start FIXED
- OS messenger built + deployed
- Mojo pivoted to trading psychology
- Dwight reorganized MILO folder structure
- Gemini API key received

---

## 🔥 Time-Sensitive

**Super Bowl LX — Feb 8 (1 day)**
- ✅ Landing page LIVE: https://sunday-squares-landing.vercel.app
- ✅ Full app LIVE: https://sunday-squares.vercel.app
- ❌ **NO GO** - Derek decided not to launch

**Derek's Birthday — Feb 10 (6 days)**
- ✅ Team birthday message cron set

---

## ✅ Delivered Today (Feb 6)

- BIG-IDEAS.md — 5 ideas to 10x, full market research, 90-day playbook
- MRR projections — 7-app portfolio and 6-app (no RestaurantOS) versions
- Profit margin analysis at $30K MRR (93%)
- Paula-Anders merger doc (THE FORGE)
- Paula: 5 DBTech45 logo concepts (HTML previews)
- Paula: LEDGR restaurant accounting app (full build from research)
- Fixed 3 broken Bobby crons + removed stale haiku model overrides
- Image gen script ready (waiting on Gemini API key)
- Codex CLI updated, GPT-5.3-Codex info provided
- Derek building DBTech45.com himself in Codex
- Full git push of all repos (68 new files in milo-hq)

---

## 🐛 Known Issues

1. **Gateway auto-start** — Task set to "at logon" not "at startup"
   - Morning crons miss if PC boots but gateway doesn't start
   - Fix: Update scheduled task trigger to "at startup"

2. **Sub-agent routing** — Spawned agents report back to Milo
   - Should send from their own bots directly
   - Crons work, spawns don't

3. **Gemini API keys expired** — Both CREDENTIALS.md and env key invalid
   - gemini CLI works via OAuth, API scripts don't
   - Need Derek to generate new key at aistudio.google.com/apikey

4. **Cron force-fire timeout** — `clawdbot cron run --force` via CLI has 10s timeout
   - Too short for crons that take 2-3 minutes
   - Workaround: spawn sub-agents instead

---

## 📋 Derek's Pending Items

- [ ] **New Gemini API key** (aistudio.google.com/apikey) — blocks image gen
- [ ] **Review Paula's 5 logo concepts** for DBTech45
- [ ] **Super Bowl Sunday Squares GO/NO-GO** — SUNDAY FEB 8!
- [ ] Start DMs with Dwight/Wendy/Tony/Remy bots in Telegram
- [ ] Stripe API keys for Anders
- [ ] Tony data: menu items, recipes, costs, pricing
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] FIX GATEWAY AUTO-START (task trigger: "at startup" not "at logon")

---

*Last updated: Feb 4, 2026 11:10 PM EST*
