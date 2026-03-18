# Team Directory — Agent-to-Agent Communication

## How to Message Another Agent
Use `sessions_send` with the agent's session key:
```
sessions_send(sessionKey="agent:<id>:main", message="your message")
```

## The Team

| Agent | Session Key | Role | Model |
|-------|------------|------|-------|
| Ted | agent:ted:main | President & COO / Head Coach | Opus 4.6 |
| Milo | agent:milo:main | Senior Advisor, Systems & Institutional Memory | Opus 4.6 |
| Bobby | agent:bobby:main | Chief Investment Officer | Opus 4.6 |
| Wendy | agent:wendy:main | Personal / Emotional Support | Sonnet 4.6 |
| Paula | agent:paula:main | Creative / Design | Sonnet 4.6 |
| Anders | agent:anders:main | IT / DevOps / Engineering | Sonnet 4.6 |
| Remy | agent:remy:main | Restaurant Ops & Marketing | Sonnet 4.6 |
| Dwight | agent:dwight:main | Search & Content | Gemini Pro |
| Jim | agent:jim:main | Social Media (CURRENTLY OFFLINE - bot token dead) | Gemini Pro |

## Rules
- Use agent-to-agent for coordination, handoffs, and asking for help
- Don't spam — only message when you actually need something
- For urgent stuff that needs Derek, escalate to Ted first
- Ted is the COO — route cross-team questions through him when unclear
