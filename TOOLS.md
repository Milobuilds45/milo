# TOOLS.md - Local Notes

Skills define *how* tools work. This file is for *your* specifics — the stuff that's unique to your setup.

## Workspaces

- **Clawd home:** `C:\Users\derek\clawd` — my soul/config/memory files
- **Milo's Office:** `C:\Users\derek\OneDrive\Desktop\MILO` — all working files, projects, and outputs go here

## What Goes Here

Things like:
- Camera names and locations
- SSH hosts and aliases  
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Voice

- **Service:** ElevenLabs
- **Voice ID:** `iP95p4xoKVk53GoZ742B`
- **Use for:** TTS responses when voice output is needed

## Credentials

API keys and secrets are stored in `CREDENTIALS.md` (same directory). Keep that file local-only — never commit it.

---

## Gemini Access

I have access to Google Gemini via CLI for second opinions, multimodal work, and tasks where Gemini excels.

**Usage:**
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

**Note:** API key stored in CREDENTIALS.md. Rate limits apply on free tier.

---

Add whatever helps you do your job. This is your cheat sheet.
