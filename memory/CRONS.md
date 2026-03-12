# Active Cron Jobs (Fixed Feb 19, 2026)

| ID | Name | Schedule | Status |
|----|------|----------|--------|
| `d157f76e` | dbtech45 dev server watchdog | every 30m | ✅ Running |
| `adf8b315` | Research Watchlist Run | 3:00 AM Daily | ✅ Fixed & enabled (model: anthropic/claude-sonnet-4-6) |
| `ad27133b` | Anders Morning Health Check | 6:00 AM Daily | ✅ Fixed & enabled (model: anthropic/claude-sonnet-4-6) |
| `512a0ef8` | Anders Weekly Audit | 9:00 AM Monday | ✅ Scheduled |

All crons fixed Feb 19. Old cron model `anthropic/gemini-3-flash-preview` was invalid — replaced with `anthropic/claude-sonnet-4-6`.

## Cron Patterns (Cardinal Rule)
- ALWAYS: `sessionTarget: isolated`, `payload.kind: agentTurn`
- NEVER: `sessionTarget: main` + `kind: systemEvent` for agent tasks (does nothing if session inactive)
- Deliver to Derek's Telegram ID: `8276970791`
- Full reference: `memory/CRON-PATTERNS.md`
