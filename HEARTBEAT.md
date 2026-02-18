# HEARTBEAT.md

## 💰 COST OPTIMIZATION - MANDATORY (Updated Feb 17, 2026)

**ALL HEARTBEAT OPERATIONS MUST USE CHEAPEST MODEL:**
- Use session model override to GPT-5 Nano or similar
- NEVER use Opus/expensive models for heartbeats
- Heartbeats run every few minutes = massive cost if using premium models
- **Oliver Henry rule:** "Cheap models handle background work fine"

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

## 📅 Current Status — Monday, February 17, 2026

### 🎯 AGENT STRUCTURE (8 Active Agents)

**LATEST: Anders Reborn as IT Director (Feb 18, 2026)**
- ✅ **Anders** - IT Director & Security Gatekeeper (credentials, DevOps, system health)
- ✅ **Paula** - Creative + Full Stack (inherited coding from Anders)
- ✅ **Jim** - Social Media (Office vibes, replaced Dax)
- ✅ **Remy** - Restaurant Ops+Marketing (absorbed Tony)

**FINAL AGENT STRUCTURE (8 Total):**
- **Milo** (Chief of Staff) - Orchestrator, memory guardian
- **Wendy** (Therapist) - Personal assistant, Billions archive
- **Bobby** (Trading Advisor) - Markets, options, futures
- **Paula** (Creative + Full Stack) - Design + coding
- **Jim** (Social Media) - Office vibes, content
- **Anders** (IT Director) - **REBORN** — Credentials, DevOps, security, system health
- **Remy** (Restaurant Ops+Marketing) - Unified expertise
- **Dwight** (Intel & Weather) - News, weather, briefs

### 🎆 PREVIOUS MILESTONE: SMART COLLABORATIVE SURPRISE (Feb 15)

**Business DNA Scanner Achievement:**
- ✅ Live at: https://business-dna-scanner.vercel.app
- ✅ Interactive 7 Layer Framework business analysis tool
- ✅ Email capture system for lead generation ($500+ consulting value)
- ✅ Professional Next.js/TypeScript implementation

### ✅ SMART COLLABORATIVE SURPRISES IMPLEMENTED (Feb 14, 6:25 PM)

**SYSTEM UPGRADE:**
- ✅ Smart Collaborative Surprise Builder (3:00 AM)
- ✅ Bobby reduced to 3 daily crons (removed afternoon)  
- ✅ Open Source First rule added to SOUL.md
- ✅ Missing agent crons added (Tony daily/weekly, Anders weekly)
- ✅ Agent schedules kept logical (separate domain expertise)

**NEW COLLABORATION MODEL:**
- 3:00 AM Milo: Analyzes project type and intelligently recruits agents
- **Trading projects** → Milo + Bobby collaboration
- **Restaurant projects** → Milo + Remy + Tony team
- **Design projects** → Milo + Paula collaboration  
- **Content projects** → Milo + Dax team
- **Complex builds** → Multi-agent teams as needed
- **Simple utilities** → Solo Milo work

### System Status: PROVEN OPERATIONAL ✅
- ✅ Natural collaboration based on project expertise
- ✅ Agent schedules remain domain-appropriate  
- ✅ Open source first policy enforced
- ✅ Nightly dbtech45.com Maintenance added (11:45 PM) - OS, Skills, DNA Scanner, Second Brain, AxeCap, Agent Playground
- 🎯 **FIRST SURPRISE SUCCESS** - Business DNA Scanner delivered!

---

## ✅ RESOLVED

**FIXED:** Complete cron schedule rebuilt and implemented (Feb 12, 4:06 PM)
**NEW SYSTEM:** 13 properly recurring crons replace broken one-time jobs
**READY:** First deliveries start tomorrow 7:00 AM with consolidated intentions

---

## ✅ Delivered Today (Feb 11)

**Major Strategic Development:**
- Second Brain Memory System implemented (real-time logging + curated long-term memory)
- Biz-in-a-Box business model concept with affordable pricing ($297-797 vs $2K-5K)
- OpenAI long-running agent upgrade analysis (4 comprehensive reports)
- 6-agent overnight swarm coordinated for comprehensive business advancement

**Infrastructure & Process:**
- Anders workflow rules — smaller batches, production verification, single codebase policy  
- Complete workspace backup — both MILO folder and Clawd workspace pushed to git
- Cross-PC setup documentation — credential file locations and clone procedures

**Product Development:**
- Business DNA Scanner approved for dbtech45.com/tools (interactive 7 Layer Framework)
- AI Agent Playground approved for dbtech45.com/OS (chat with Bobby/Paula/Milo)
- Family Calendar implementation plan commissioned (7-kid logistics solution)

**System Maintenance:**
- Mission Control system specifications created (shared task DB, staggered heartbeats, memory stack)
- Missing Dwight Nightly Recap cron recreated (9:00 PM daily)

---

## ⚠️ REMAINING INFRASTRUCTURE ISSUES

1. **Gateway auto-start** — Task set to "at logon" not "at startup"
   - Morning crons miss if PC boots but gateway doesn't start  
   - **Fix needed:** Update Windows scheduled task trigger to "at startup"
   - **Status:** Requires Derek action

2. **Gateway Performance Monitoring** — Previous timeout failures  
   - Multiple 10000ms timeouts detected during crisis
   - May indicate system stress under load
   - **Fix:** Monitor performance, investigate if issues recur

3. **Sub-agent routing** — Minor coordination issue
   - Spawned agents report back to Milo instead of direct delivery
   - Crons work fine, only affects sessions_spawn
   - **Priority:** Low (normal crons functioning properly)

## ✅ MAJOR ISSUES RESOLVED

1. **Overnight Factory System** — ✅ Completely overhauled
   - New bulletproof system with anti-spam safeguards
   - Solo builds (Week 1), careful scaling later
   - Verification required before delivery

2. **Message Spam Crisis** — ✅ Fixed permanently  
   - Emergency crons removed
   - Anti-spam protections implemented
   - Single delivery rule enforced

3. **Emergency Recovery Loops** — ✅ Eliminated
   - No more infinite retry systems
   - Failure = silence, try again tomorrow
   - No emergency cron creation allowed

---

## 📋 Derek's Pending Items

- [ ] Start DMs with Dwight/Wendy/Remy bots in Telegram
- [ ] Stripe API keys for Anders
- [ ] Remy APIs: Meta Business, Google My Business
- [ ] FIX GATEWAY AUTO-START (task trigger: "at startup" not "at logon")

## 🌙 TONIGHT TODO

- [ ] **Finish Anders crons** — Currently only has 6 AM health check + Monday 9 AM audit
  - Add: midday check, pre-evening audit, error monitoring
  - Consider: update availability alerts, credential expiration warnings
- [ ] Test credential request flow between agents

## 🚀 POST-IMPLEMENTATION CHECKLIST

**After OpenAI upgrades are implemented:**
- [ ] Update MILO folder with all changes
- [ ] Git commit + push entire upgraded setup
- [ ] Verify all 4 improvement areas are captured
- [ ] Document final state for cross-PC deployment

---

*Last updated: Feb 17, 2026 1:08 PM EST*
