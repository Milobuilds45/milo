import requests

headers = {'xi-api-key': 'sk_602e05e95d0f7da51d5082477f5ece76187717a7174ba455'}

bobby_text = """Listen, the market doesn't care about your feelings. It doesn't care about your mortgage, your kids college fund, none of it. It only cares about one thing - being right. And right now, the setup is clear. We've got weakness in tech, rotation into energy, and the Fed is boxed in. This is where money gets made. So the question is - are you ready to pull the trigger, or are you gonna watch from the sidelines again?"""

# Best candidates for Bobby Axelrod vibe
voices = [
    ("Adam", "pNInz6obpgDQGcFmaJgB", "Dominant, Firm"),
    ("Brian", "nPczCjzI2devNBz1zQrb", "Deep, Resonant, Classy"),
    ("Eric", "cjVigY5qzO86Huf0OWal", "Smooth, Trustworthy"),
    ("Liam", "TX3LPaxmHKxFdv7VOQHJ", "Energetic, Confident"),
]

for name, voice_id, desc in voices:
    print(f"Generating {name}...")
    
    response = requests.post(
        f'https://api.elevenlabs.io/v1/text-to-speech/{voice_id}',
        headers={
            **headers,
            'Content-Type': 'application/json'
        },
        json={
            'text': bobby_text,
            'model_id': 'eleven_multilingual_v2',
            'voice_settings': {
                'stability': 0.5,
                'similarity_boost': 0.75,
                'style': 0.4,
                'use_speaker_boost': True
            }
        }
    )
    
    if response.status_code == 200:
        filename = f'C:/Users/derek/clawd/voice-samples/11labs-bobby-{name.lower()}.mp3'
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"  Saved: {filename}")
    else:
        print(f"  Error: {response.status_code} - {response.text[:200]}")

print("\nDone!")
