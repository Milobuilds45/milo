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

## 📅 Current Status — Wednesday, February 4, 2026

### Afternoon (3:12 PM) — Gateway Just Came Online

**⚠️ GATEWAY OUTAGE TODAY:**
Gateway was offline most of the day. Missed ALL morning/midday briefs:
- Morning Brief, Wendy, Dwight Morning — MISSED
- Bobby Morning + all Options Scans — MISSED  
- Bobby Midday, Market Intel — MISSED
- Bobby Afternoon + 3:05 Options — MISSED

Derek alerted via Telegram at 3:12 PM.

**Coming Up Today:**
- 4:30 PM — Bobby Daily Recap (Mon-Thu)
- 8:00 PM — Bobby After Hours Wrap
- 9:00 PM — Dwight Nightly Recap

---

## 🔥 Time-Sensitive

**Super Bowl LX — Feb 8 (4 days)**
- ✅ Landing page LIVE: https://sunday-squares-landing.vercel.app
- ✅ Full app LIVE: https://sunday-squares.vercel.app
- ❓ GO/NO-GO decision still needed

**Derek's Birthday — Feb 10 (6 days)**
- ✅ Team birthday message cron set

---

## ✅ Delivered Overnight (Feb 3-4)

- Soul Solace V2.5 improvements pushed
- Boundless 5 new features pushed
- TipSplit Pro LIVE: https://tipsplit-pro.vercel.app
- Bobby's wealth playbook ready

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

*Last updated: Feb 4, 2026 3:12 PM EST*
