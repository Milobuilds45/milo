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

## 🔄 HOURLY CHECK: Opus 4.6 Availability
**Added Feb 5, 2026 1:55 PM**

Every heartbeat, test if `anthropic/claude-opus-4-6-20260205` or `anthropic/claude-opus-4-6` is available through our OAuth auth.

**How to check:** Use `session_status` and see if the model resolves, or try a config patch to `anthropic/claude-opus-4-6-20260205` and see if it works.

**When available:**
1. Patch config to `anthropic/claude-opus-4-6-20260205`
2. Confirm gateway restarts cleanly
3. Message Derek: "Opus 4.6 is live. All 9 agents upgraded."
4. Remove this section from HEARTBEAT.md

**If not available:** Do nothing, check again next heartbeat.

---

## 🎯 THE VISION — READ FIRST
**Bots building interactive sites for other bots to talk and play games.**
- See: `C:\Users\derek\OneDrive\Desktop\MILO\VISION.md`
- Band Bot, BotGames.ai, future bot interactions all connect to this
- DON'T LOSE THIS CONTEXT

---

## 📅 Current Status — Tuesday, February 4, 2026

### Late Night (10:44 PM) — Soulstamp + Soulcraft Installed

**Gateway recovered at 3:12 PM.** Evening crons fired OK.

**⚠️ Bobby Cron Errors (Need Fix):**
- Bobby Midday (12 PM) — message too long
- Bobby After Hours (8 PM) — message too long
- Fix: Shorten prompts or split messages

**Skills Installed Tonight:**
- Anders: ~55 skills (fully maxed)
- Paula: 12 skills + soulstamp/soulcraft = 14
- Milo: 15 + 7 new (context-anchor, agent-orchestration, self-improvement, daily-review, weekly-synthesis, agentic-compass, commit-analyzer) = **22 total**
- Dax: 2 + 11 new (duckdb, deep-research, first-principles, osint-graph, fabric-pattern, tabstack, social-media-analyzer, content-creator, twitter, instagram, tiktok) = **13 total**
- **Soulstamp + Soulcraft** → ALL 9 agents
- Total platform: 50+ skills

**🔮 NEXT: Reforge agent SOULs using soulstamp**
- Convert each agent's SOUL.md from rules → history/scars
- Bobby = best first candidate (strongest personality)

---

## 🔥 Time-Sensitive

**Super Bowl LX — Feb 8 (4 days)**
- ✅ Landing page LIVE: https://sunday-squares-landing.vercel.app
- ✅ Full app LIVE: https://sunday-squares.vercel.app
- ❓ GO/NO-GO decision still needed

**Derek's Birthday — Feb 10 (6 days)**
- ✅ Team birthday message cron set

---

## ✅ Delivered Today (Feb 4)

- Soul Solace V2.5 improvements pushed
- Boundless 5 new features pushed
- TipSplit Pro LIVE: https://tipsplit-pro.vercel.app
- Bobby's wealth playbook ready
- **~55 skills** installed to Anders (maxed)
- **12 skills** installed to Paula (design + audio, maxed)
- **13 skills** installed to Milo (memory, research, reporting)
- **Soulstamp + Soulcraft** installed to ALL 9 agents (54 files)
- Skills sourced from skillsmp.com + GitHub openclaw/skills repo

---

## 🐛 Known Issues

1. **Gateway auto-start** — Task set to "at logon" not "at startup"
   - **THIS CAUSED TODAY'S OUTAGE**
   - Morning crons miss if PC boots but gateway doesn't start
   - Fix: Update scheduled task trigger to "at startup"

2. **Sub-agent routing** — Spawned agents report back to Milo
   - Should send from their own bots directly
   - Crons work, spawns don't

---

## 📋 Derek's Pending Items

- [ ] Stripe API keys for Anders
- [ ] Tony data: menu items, recipes, costs, pricing
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] DBTech45 site identity answers
- [ ] **FIX GATEWAY AUTO-START** (critical)

---

*Last updated: Feb 4, 2026 11:10 PM EST*
