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

## 🎯 THE VISION — READ FIRST
**Bots building interactive sites for other bots to talk and play games.**
- See: `C:\Users\derek\OneDrive\Desktop\MILO\VISION.md`
- Band Bot, BotGames.ai, future bot interactions all connect to this
- DON'T LOSE THIS CONTEXT

---

## 📅 Current Status — Tuesday, February 3, 2026

### Overnight Mode (10:07 PM) — Derek sleeping

**Active Tasks:**
1. Anders: Soul Solace critique + improvements
2. Anders: Boundless critique + improvements
3. Anders: SURPRISE PROJECT (not Derek's idea, will blow his mind)
4. Bobby: Mindblowing market insight for morning

**Delivered Tonight:**
- Soul Solace V2 LIVE: https://soulsolace-v2.vercel.app
- Boundless Stripe integration complete
- Marketing plan refined by Grant
- Test prayer video rendered

**Morning Deliverables (by 7 AM):**
- [x] Bobby's mindblowing market report ✅ DONE - Wealth playbook ready
- [x] Anders' surprise project ✅ DONE - TipSplit Pro LIVE: https://tipsplit-pro.vercel.app
- [x] Improved Soul Solace V2 ✅ DONE - V2.5 pushed (onboarding, streaks, daily prayer, video styles, share buttons, premium gates)
- [x] Improved Boundless ✅ DONE - 5 new features pushed
- [ ] Morning brief ready
- [ ] Soul Solace V2 deploy fix needed

---

### Earlier (9:55 PM)

**Soul Solace V2 🚀**
- Cloned from 7LayerLabs/Soulsolace
- New repo: https://github.com/7LayerLabs/soulsolace-v2
- Location: `C:\Users\derek\OneDrive\Desktop\MILO\projects\soulsolace-v2`
- V2-SPEC.md written — Remotion video generation, Stripe, premium tiers
- Anders spawned to build Phase 1 (video generation)
- Goal: Make it the "Hallow killer" — sellable prayer app

---

### Earlier Tonight (8:15 PM - 9:10 PM)

**Anders V2 ✅**
- Full SOUL.md rewrite — Pieter Levels + George Hotz energy
- Paula = Vision, Anders = Execution workflow
- memory-bank.md created for project tracking
- Pushed to GitHub

**Dwight Crons Fixed ✅**
- Morning + Nightly crons updated with explicit SOUL.md read
- 9 PM recap came through in proper Dwight voice

**Wendy Miss Diagnosed**
- Gateway wasn't running at 7:00 AM (started at 6:29 PM)
- Need to fix scheduled task to start at system boot, not logon

**Stripe Decision**
- One DBTECH45 account for all projects
- Derek getting API keys — added to Monday TODO reminder

**Monday TODO Cron ✅**
- 8 AM every Monday — sends pending items list

---

## 🔥 Time-Sensitive

**Super Bowl LX — Feb 8 (5 days)**
- ✅ Landing page LIVE: https://sunday-squares-landing.vercel.app
- ✅ Full app LIVE: https://sunday-squares.vercel.app
- ❓ GO/NO-GO decision still needed

**Derek's Birthday — Feb 10 (7 days)**
- ✅ Team birthday message cron set

---

## 🐛 Known Issues

1. **Gateway auto-start** — Task set to "at logon" not "at startup"
   - Morning crons miss if PC boots but gateway doesn't start
   - Fix: Update scheduled task trigger

2. **Sub-agent routing** — Spawned agents report back to Milo
   - Should send from their own bots directly
   - Crons work, spawns don't

3. ~~**Day of week accuracy**~~ ✅ FIXED — Always verify with system time

4. ~~**Dwight stale sports data**~~ ✅ FIXED — Added date verification + freshness filters to prompts

---

## 📋 Derek's Pending Items

- [ ] Stripe API keys for Anders
- [ ] Tony data: menu items, recipes, costs, pricing
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] DBTech45 site identity answers

---

*Last updated: Feb 3, 2026 9:10 PM EST*
