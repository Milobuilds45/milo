import requests

headers = {'xi-api-key': 'sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455'}

# Rewritten in Bobby Axelrod voice - outcome-obsessed, confident, fast, sharp
bobby_axe_text = """Here's the play. Tech is bleeding out. Energy is the move. The Fed? Boxed in. Can't cut, can't hike. Trapped.

That's not a problem. That's leverage.

While everyone else is crying about their Netflix calls, we rotate. Williams just broke to all-time highs. Oil majors are printing. Gold's holding above forty-seven hundred.

Two paths. You ride the momentum. Or you watch someone else take your money.

I know which one I'm picking.

Friday's job number is the catalyst. Weak print, recession trade kicks in. Strong print, risk-on rips. Either way, we're positioned.

That's not hope. That's edge.

Your move."""

# Brian and Eric with tuned settings for Axe energy
voices = [
    ("Brian", "nPczCjzI2devNBz1zQrb"),
    ("Eric", "cjVigY5qzO86Huf0OWal"),
]

for name, voice_id in voices:
    print(f"Generating {name} (Axe mode)...")
    
    response = requests.post(
        f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}',
        headers={
            **headers,
            'Content-Type': 'application/json'
        },
        json={
            'text': bobby_axe_text,
            'model_id': 'eleven_multilingual_v2',
            'voice_settings': {
                'stability': 0.3,  # Lower = more variation, more intense
                'similarity_boost': 0.8,
                'style': 0.6,  # Higher = more expressive
                'use_speaker_boost': True
            }
        }
    )
    
    if response.status_code == 200:
        filename = f'C:/Users/derek/clawd/voice-samples/11labs-bobby-{name.lower()}-axe.mp3'
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"  Saved: {filename}")
    else:
        print(f"  Error: {response.status_code} - {response.text[:200]}")

print("\nDone!")
