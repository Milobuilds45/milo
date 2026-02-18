# TOOLS.md - Local Notes

Skills define *how* tools work. This file is for *your* specifics — the stuff that's unique to your setup.

## Workspaces

- **Clawd home:** `C:\Users\derek\clawd` — my soul/config/memory files
- **Milo's Office:** `C:\Users\derek\OneDrive\Desktop\MILO` — all working files, projects, and outputs go here

## 🚨 Deployment Accounts — MANDATORY

**All Milo deployments MUST use these accounts:**

| Service | Account | Notes |
|---------|---------|-------|
| **Git** | Milobuilds45 | github.com/Milobuilds45 — push all code here |
| **Hosting** | Hetzner/Coolify | 178.156.253.81:8000 — deploy everything here |

**❌ NO MORE VERCEL DEPLOYMENTS** (Feb 18, 2026)
- Vercel was costing Derek $350/month
- Hetzner is $17.99/month for the same thing
- Coolify = self-hosted Vercel replacement

**NEVER deploy to Derek's accounts:**
- ❌ 7LayerLabs (GitHub)
- ❌ sevenlayerlabs (Vercel)
- ❌ Vercel (any account — we're off Vercel entirely)

Before deploying any project:
1. Check `git remote -v` → must point to Milobuilds45
2. Deploy via Coolify dashboard or API (NOT Vercel)
3. If private repo, ensure GitHub App is configured in Coolify

## 🖥️ Hetzner / Coolify Deployment (Feb 18, 2026)

**Server:** 178.156.253.81 (Ashburn, VA) — CPX31 $17.99/mo
**Dashboard:** http://178.156.253.81:8000
**Credentials:** See CREDENTIALS.md under "Hetzner VPS"

### How to Deploy
```bash
# Via API - restart existing app
curl -X POST "http://178.156.253.81:8000/api/v1/applications/{uuid}/restart" \
  -H "Authorization: Bearer {COOLIFY_ROOT_TOKEN}"

# Or use dashboard at http://178.156.253.81:8000
```

### Running Apps
| App | UUID | Status |
|-----|------|--------|
| dbtech45 (main) | fwcc8cg8cww8kk8o8cws8gso | ✅ Running |
| dbtech-os | qs0cowgkgs0w48oc88kswooc | ✅ Running |
| soulsolace | nc80sw0okkg08s4kwg4080wk | ✅ Running |
| soul-solace-app | ngsw08k8sg0owcc8w4o8ssk0 | ✅ Running |

### Key Notes
- Nixpacks auto-detects Next.js
- Traefik handles SSL via Let's Encrypt
- Private repos need GitHub App integration in Coolify
- Public repos use "Public GitHub Repository" source

## 🚨 Git Remote Safety — LEARNED LESSON (2026-02-11)

**Bare `git push` pushed to 7LayerLabs (Derek's account) instead of Milobuilds45.**

Root cause: `branch.master.remote` was set to `backup` (7LayerLabs). 

**Fix applied to ALL project repos:**
- `git config branch.master.remote origin` (Milobuilds45)
- `git config remote.pushDefault origin` (Milobuilds45)
- 7LayerLabs remote renamed to `backup`

**Before ANY git push, verify:**
```bash
git config --get remote.pushDefault  # Must say "origin"
git config --get branch.master.remote  # Must say "origin"
```

**Rule:** NEVER push to 7LayerLabs. Always Milobuilds45. No exceptions.

## What Goes Here

Things like:
- Camera names and locations
- SSH hosts and aliases  
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Voice

### Agent Voice Assignments
| Agent | Voice | Provider | Speed | Voice ID |
|-------|-------|----------|-------|----------|
| **Milo** | Chris | ElevenLabs | 1.0x | iP95p4xoKVk53GoZ742B |
| **Wendy** | Jessica | ElevenLabs | 1.0x | cgSgspJ2msm6clMCkdW9 |
| **Bobby** | Eric | ElevenLabs | 1.0x | cjVigY5qzO86Huf0OWal |
| **Remy** | Ballard | OpenAI TTS | 1.15x | ballad |

### Default (Edge TTS fallback)
- **Voice:** `en-US-SteffanNeural` (Steffan)
- **Use for:** Quick TTS when premium not needed

### API Keys
- OpenAI TTS: In CREDENTIALS.md
- ElevenLabs: In CREDENTIALS.md

## Credentials

API keys and secrets are stored in `CREDENTIALS.md` (same directory). Keep that file local-only — never commit it.

---

## 🧠 Brain Architecture (Jan 31, 2026)

| Function | Tool | Status |
|----------|------|--------|
| **Brain** | Claude Opus 4.5 | ✅ Default model |
| **Coding** | Codex CLI | ✅ Ready |
| **Web Search** | Gemini | ✅ Ready |
| **Social Search** | Grok X Search | ✅ **WORKING** |

## Grok X Search (Social/Twitter)

```bash
python scripts/grok_search.py "what's trending in AI"
python scripts/grok_search.py "@elonmusk latest"
python scripts/grok_search.py --web "news query"
```
- Real-time X/Twitter search
- Use for: social sentiment, trending topics, account analysis
- API key in CREDENTIALS.md

## Gemini Access

```bash
gemini "prompt here"
gemini --model gemini-2.0-flash "prompt"
gemini --model gemini-2.0-pro-exp "complex task"
```

**When to use:**
- Image analysis/generation
- Quick fact-checking or second opinion
- Bulk/cheap processing (Flash is dirt cheap)
- Tasks where Gemini has an edge

**Note:** API key stored in CREDENTIALS.md.

## Agent API Access

All agents now have scripts in their `scripts/` folder:

| Agent | Grok (X Search) | Gemini (Web) | Voice | Skills |
|-------|-----------------|--------------|-------|--------|
| Bobby | ✅ | ✅ | ✅ ElevenLabs Eric | 25 skills |
| Wendy | ❌ | ❌ | ✅ OpenAI Sage | 0 |
| Dax | ✅ | ✅ | ❌ | 0 |
| Paula | ❌ | ✅ | ❌ | 12 skills |
| Tony | ❌ | ✅ | ❌ | 0 |

---

## Remotion (Video Generation)

**Location:** `C:\Users\derek\OneDrive\Desktop\MILO\remotion-studio`

**What it does:** Create videos programmatically with React

**Commands:**
```bash
cd C:\Users\derek\OneDrive\Desktop\MILO\remotion-studio
npm run dev          # Launch studio (preview in browser)
npx remotion render src/index.ts HelloWorld out/video.mp4
```

**Use cases:**
- Market recap videos (animated charts, stats)
- Personalized content (data-driven)
- Social clips (quote cards, highlights)
- Restaurant promos (menu spotlights)
- Sunday Squares (pool reveals, winners)

**Key concepts:**
- `useCurrentFrame()` — current frame number
- `useVideoConfig()` — fps, duration, dimensions
- `interpolate()` — animate values over frames
- Compositions = React component + video metadata

---

---

## 🧩 Installed Skills (34 total)

### Shared (All Agents)
| Skill | Purpose |
|-------|---------|
| daily-brief | Morning news briefing |
| market-intel | Commodity prices for restaurant |
| options-scan | Options activity scanner |
| repo-scan | Repository scanner |
| twitter-monitor | Twitter account monitoring |
| x-trends | X/Twitter trending topics |
| setup-api-key | ElevenLabs API key setup |
| soulstamp | History-based identity forging (Brandon Sanderson) |
| soulcraft | Guided SOUL.md creation/improvement wizard |

### Milo (Chief of Staff) — 13 Skills
| Skill | Purpose |
|-------|---------|
| memory-systems | Memory architecture patterns |
| context-optimization | Token efficiency, compaction |
| multi-agent-patterns | Delegation, orchestration |
| executing-plans | Batch execution with checkpoints |
| deep-research | Autonomous Gemini research |
| content-research-writer | Write with citations |
| technews | TechMeme aggregation |
| work-report | Reports from git commits |
| internal-comms | Status reports, 3P updates |
| project-context-sync | Living project state docs |
| brainstorming | Idea → Plan |
| mcp-builder | Build MCP servers |
| conventional-commits | Standard commit format |

### Paula (Creative Director) — 12 Skills
| Skill | Purpose |
|-------|---------|
| frontend-design | Anti-AI-slop web design |
| canvas-design | Visual art → PNG/PDF |
| ui-ux-pro-max | 50 styles, 97 palettes, 57 fonts |
| brand-guidelines | Consistent branding |
| algorithmic-art | Generative art with p5.js |
| remotion-video-toolkit | Programmatic video |
| web-asset-generator | Favicons, icons, social images |
| text-to-speech | Voice synthesis |
| speech-to-text | Transcription |
| music | AI music generation |
| sound-effects | Audio from descriptions |
| agents | Voice AI assistants |

*Installed: Feb 4, 2026 — sourced from skillsmp.com + GitHub*

---

## 🧬 Business DNA Scanner (Approved Feb 11, 2026)

**Location:** dbtech45.com/tools/dna-scanner  
**Purpose:** Interactive 7 Layer Framework business analysis tool

### Concept Overview
- **Guided questionnaire** through all 7 layers of Derek's framework
- **Dynamic scoring** with personalized feedback 
- **PDF report generation** with email capture (lead generation goldmine)
- **Consultation upsell** for low-scoring business ideas

### Technical Implementation  
- **Step-by-step wizard** (7 distinct phases)
- **Conditional logic** - follow-up questions based on answers
- **Real-time scoring** - each layer gets 1-10 rating
- **Data visualization** - radar chart of business strengths/weaknesses  
- **PDF generation** - professional business analysis report
- **Email capture** - gated behind report delivery

### Lead Generation Value
- **Free business analysis** (easily $500+ consulting value)
- **Email list building** for future marketing
- **Consultation pipeline** for low-scoring submissions
- **Case study material** from real user data

### Status: **PRIORITY BUILD** - Added to Anders overnight mission

---

Add whatever helps you do your job. This is your cheat sheet.
