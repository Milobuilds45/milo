# DEBUG: Finding Consistent Agent Communication Method

Derek: "Everybody has working Telegram bots. Everybody has a chat ID. You are just not communicating to them the way you are supposed to."

## Methods Tried (FAILED):
1. ❌ `sessions_spawn` → Creates subagents without proper Telegram delivery context
2. ❌ `sessions_send` → Times out consistently 
3. ❌ `message` with agent name → "Unknown target"

## What I Know:
- Main agent sessions exist with deliveryContext:
  - agent:anders:main → accountId: "anders" → to: "telegram:8276970791"
  - agent:paula:main → accountId: "paula" → to: "telegram:8276970791" 
  - agent:tony:main → accountId: "tony" → to: "telegram:8276970791"

## Need To Find:
- The exact method Derek expects for CONSISTENT communication
- How to message agents so they can respond via their Telegram bots
- The proper chat IDs or targeting method

Derek emphasized: "Number one rule is consistency. Everything has to be consistent."