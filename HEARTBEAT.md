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

### Afternoon (3:15 PM) — DBTech45 Rebuild In Progress

**All Bobby crons FIXED** (shorter prompts + 3500 char limit). Haiku model overrides removed from all crons.

**Derek building DBTech45.com** in Codex right now. Paula delivered 5 logo concepts.

**Big Ideas delivered** → MILO/BIG-IDEAS.md (5 ideas to 10x)
**Paula-Anders merger doc** → MILO/PAULA-ANDERS-MERGED.md ("The Forge")
**MRR projections delivered** for full portfolio (with and without RestaurantOS)
**Profit margin analysis** — 93% at $30K MRR

**GPT-5.3-Codex** launched Feb 5 — Derek updated CLI, on 5.2 for now (5.3 rolling out)

---

## 🔥 Time-Sensitive

**Super Bowl LX — Feb 8 (4 days)**
- ✅ Landing page LIVE: https://sunday-squares-landing.vercel.app
- ✅ Full app LIVE: https://sunday-squares.vercel.app
- ❓ GO/NO-GO decision still needed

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
