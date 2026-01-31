# Cron Patterns — LESSONS LEARNED

*Created: 2026-01-31 after Bobby's 5pm bet check failed*

---

## ❌ WRONG PATTERN (Don't Use)

```json
{
  "agentId": "bobby",
  "sessionTarget": "main",
  "payload": {
    "kind": "systemEvent",
    "text": "Do something..."
  }
}
```

**Why it fails:** Sends a systemEvent to Bobby's main session, but if that session isn't actively running or doesn't process systemEvents, it does nothing (0ms duration).

---

## ✅ CORRECT PATTERN (Always Use This)

```json
{
  "sessionTarget": "isolated",
  "wakeMode": "next-heartbeat",
  "payload": {
    "kind": "agentTurn",
    "message": "Your full instructions here including persona, web_search requirements, etc.",
    "deliver": true,
    "channel": "telegram",
    "to": "8276970791"
  }
}
```

**Why it works:**
- `sessionTarget: "isolated"` → Spawns a fresh session just for this task
- `kind: "agentTurn"` → Actually runs the agent with the message
- `deliver: true` → Sends the result directly to Telegram
- `to: "8276970791"` → Derek's direct chat (reliable, doesn't change)

---

## ⚠️ Group Chat IDs

Group IDs change when:
- Group is upgraded to supergroup (Telegram does this when you add a bot as admin)
- Bot is kicked and re-added

**Solution:** For reliable delivery, target Derek's direct ID `8276970791` instead of group IDs. Groups are nice-to-have but fragile.

---

## 🔧 Cron Checklist (Before Creating)

1. [ ] Using `sessionTarget: "isolated"`?
2. [ ] Using `kind: "agentTurn"` (not `systemEvent`)?
3. [ ] Has `deliver: true`?
4. [ ] Targeting Derek's direct ID or a verified group ID?
5. [ ] Full instructions in message (persona, verification, sources)?
6. [ ] Test it manually first if possible

---

## 📋 Template for Agent Tasks

```json
{
  "name": "Descriptive Name",
  "enabled": true,
  "deleteAfterRun": true,
  "schedule": {
    "kind": "cron",
    "expr": "0 17 31 1 *",
    "tz": "America/New_York"
  },
  "sessionTarget": "isolated",
  "wakeMode": "next-heartbeat",
  "payload": {
    "kind": "agentTurn",
    "message": "**READ FIRST:** C:\\Users\\derek\\OneDrive\\Desktop\\MILO\\team\\STANDARDS.md\n\nYou are [PERSONA]. Read your SOUL.md at [PATH].\n\n**TASK:**\n1. web_search for [DATA NEEDED]\n2. [INSTRUCTIONS]\n3. Deliver in [PERSONA] voice\n\n**Include source URLs.**",
    "deliver": true,
    "channel": "telegram",
    "to": "8276970791"
  }
}
```

---

*Never use `systemEvent` for agent tasks. Never trust group IDs to stay stable.*
