# API Keys Reference — ALL AGENTS READ THIS

**Last Updated: Feb 11, 2026**

This file exists because agents lose context between sessions.
If you need an API key, it's in `C:\Users\derek\clawd\CREDENTIALS.md`.
DO NOT tell Derek "I can't find it." READ THE FILE.

## Available Keys (in CREDENTIALS.md)

| Service | Env Var Name | Status |
|---------|-------------|--------|
| Anthropic (Claude) | ANTHROPIC_API_KEY | Active |
| OpenAI (GPT) | OPENAI_API_KEY | Active |
| Google (Gemini) | GOOGLE_API_KEY | Active |
| xAI (Grok) | XAI_API_KEY | Active |
| Groq (Llama) | GROQ_API_KEY | Active |
| ElevenLabs (TTS) | ELEVENLABS_API_KEY | Active |
| Polygon (Markets) | POLYGON_API_KEY | Active |
| Alpha Vantage | ALPHA_VANTAGE_API_KEY | Active |
| Twilio (SMS) | TWILIO_ACCOUNT_SID + TWILIO_AUTH_TOKEN | Active |

## Vercel Projects + Env Status

| Project | Account | Env Vars Set |
|---------|---------|-------------|
| dbtech45 (Milo) | milobuilds45 | ANTHROPIC, OPENAI, GOOGLE, XAI, GROQ |
| dbtech45 (Derek) | sevenlayerlabs | NEEDS SETUP — Derek must add from Vercel dashboard |

## Rules

1. **NEVER say "I don't have the key"** — read CREDENTIALS.md first
2. **When Derek gives you a new key** — IMMEDIATELY add it to CREDENTIALS.md
3. **When setting up a new project** — run `node scripts/sync-vercel-env.js`
4. **When in doubt** — `cat CREDENTIALS.md`

## Sync Script

```bash
# Sync all keys to a Vercel project
node C:\Users\derek\clawd\scripts\sync-vercel-env.js --project C:\Users\derek\OneDrive\Desktop\MILO\projects\dbtech45
```
